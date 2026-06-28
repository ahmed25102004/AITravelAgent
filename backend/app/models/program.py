from sqlalchemy import Column, Integer, String, Text, Float, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from ..db.session import Base


class Program(Base):
    __tablename__ = "programs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    destination = Column(String)
    duration_days = Column(Integer)
    price = Column(Float)
    price_currency = Column(String, default="USD")
    type = Column(String)
    max_people = Column(Integer)
    includes = Column(JSON, default=list)
    excludes = Column(JSON, default=list)
    images = Column(JSON, default=list)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
