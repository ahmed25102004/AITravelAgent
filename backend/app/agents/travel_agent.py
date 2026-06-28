from typing import TypedDict, Annotated, Sequence
from langgraph.graph import StateGraph, END
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from sqlalchemy.orm import Session
from ..services.rag_service import RAGService
from ..core.config import settings
import operator


class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    customer_id: int
    next_step: str


class TravelAgent:
    def __init__(self, db: Session):
        self.db = db
        self.rag_service = RAGService(db)
        self.llm = ChatOpenAI(model="gpt-4o", api_key=settings.OPENAI_API_KEY)
        self.graph = self._build_graph()

    def _build_graph(self) -> StateGraph:
        graph = StateGraph(AgentState)

        graph.add_node("process_message", self._process_message)
        graph.add_node("retrieve_info", self._retrieve_info)
        graph.add_node("generate_response", self._generate_response)

        graph.set_entry_point("process_message")
        graph.add_edge("process_message", "retrieve_info")
        graph.add_edge("retrieve_info", "generate_response")
        graph.add_edge("generate_response", END)

        return graph.compile()

    def _process_message(self, state: AgentState) -> AgentState:
        state["next_step"] = "retrieve"
        return state

    def _retrieve_info(self, state: AgentState) -> AgentState:
        last_message = state["messages"][-1].content
        results = self.rag_service.search(last_message)
        context = "\n\n".join([r.content for r in results])
        state["messages"].append(AIMessage(content=f"Context: {context}"))
        return state

    def _generate_response(self, state: AgentState) -> AgentState:
        system_prompt = """You are a professional travel agent assistant. Use only the provided context to answer customer questions.
        Always respond in the customer's language. If you don't have the information, politely inform the customer and offer to connect them to a human agent.
        You can help with:
        - Explaining travel programs
        - Recommending programs based on needs
        - Answering questions about prices, dates, offers
        - Coordinating reservations
        - Collecting customer information
        """
        messages = [HumanMessage(content=system_prompt)] + state["messages"]
        response = self.llm.invoke(messages)
        state["messages"].append(response)
        return state

    def run(self, customer_id: int, user_message: str) -> str:
        initial_state = AgentState(
            messages=[HumanMessage(content=user_message)],
            customer_id=customer_id,
            next_step=""
        )
        result = self.graph.invoke(initial_state)
        return result["messages"][-1].content
