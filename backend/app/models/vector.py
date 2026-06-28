from sqlalchemy import Column, Integer, String, Text
from pgvector.sqlalchemy import Vector
from ..db.session import Base


class VectorStore(Base):
    __tablename__ = "vector_store"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)
    metadata_ = Column(String, name="metadata")
    embedding = Column(Vector(1536))
