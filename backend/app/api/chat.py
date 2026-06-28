from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..db.session import get_db
from ..models.customer import Customer
from ..models.message import Message, MessageSender, MessagePlatform
from ..agents.travel_agent import TravelAgent
from ..services.rag_service import RAGService

router = APIRouter()


class ChatRequest(BaseModel):
    customer_id: int
    message: str
    platform: MessagePlatform = MessagePlatform.WEBSITE


class ChatResponse(BaseModel):
    response: str


@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.id == request.customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    user_msg = Message(
        customer_id=request.customer_id,
        content=request.message,
        sender=MessageSender.CUSTOMER,
        platform=request.platform
    )
    db.add(user_msg)

    agent = TravelAgent(db)
    response = agent.run(request.customer_id, request.message)

    assistant_msg = Message(
        customer_id=request.customer_id,
        content=response,
        sender=MessageSender.ASSISTANT,
        platform=request.platform
    )
    db.add(assistant_msg)
    db.commit()

    return ChatResponse(response=response)
