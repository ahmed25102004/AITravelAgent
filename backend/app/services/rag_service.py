from typing import List, Dict, Any
from sqlalchemy.orm import Session
from openai import OpenAI
from ..models.vector import VectorStore
from ..core.config import settings
import json

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class RAGService:
    def __init__(self, db: Session):
        self.db = db

    def get_embedding(self, text: str) -> List[float]:
        response = client.embeddings.create(
            input=text,
            model="text-embedding-3-small"
        )
        return response.data[0].embedding

    def add_document(self, content: str, metadata: Dict[str, Any] = None):
        embedding = self.get_embedding(content)
        vector_store = VectorStore(
            content=content,
            metadata_=json.dumps(metadata) if metadata else None,
            embedding=embedding
        )
        self.db.add(vector_store)
        self.db.commit()

    def search(self, query: str, top_k: int = 5) -> List[VectorStore]:
        query_embedding = self.get_embedding(query)
        results = self.db.query(VectorStore).order_by(
            VectorStore.embedding.l2_distance(query_embedding)
        ).limit(top_k).all()
        return results
