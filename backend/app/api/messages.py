from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..db.session import get_db
from ..models.message import Message
from ..schemas.message import MessageCreate, MessageRead

router = APIRouter()


@router.post("/", response_model=MessageRead, status_code=201)
def create_message(message: MessageCreate, db: Session = Depends(get_db)):
    db_message = Message(**message.model_dump())
    db.add(db_message)
    db.commit()
    db.refresh(db_message)
    return db_message


@router.get("/customer/{customer_id}", response_model=List[MessageRead])
def get_customer_messages(customer_id: int, db: Session = Depends(get_db)):
    return db.query(Message).filter(Message.customer_id == customer_id).order_by(Message.created_at).all()
