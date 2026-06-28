from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, JSON, Float, Enum as SQLEnum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from enum import Enum
from ..db.session import Base


class ReservationStatus(str, Enum):
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"


class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    program_id = Column(Integer, ForeignKey("programs.id"))
    trip_id = Column(Integer, ForeignKey("trips.id"), nullable=True)
    status = Column(SQLEnum(ReservationStatus), default=ReservationStatus.PENDING)
    number_of_people = Column(Integer)
    total_price = Column(Float)
    special_requests = Column(JSON, default=dict)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    customer = relationship("Customer")
    program = relationship("Program")
    trip = relationship("Trip")
