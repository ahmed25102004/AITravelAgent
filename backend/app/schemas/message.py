from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from ..models.message import MessageSender, MessagePlatform


class MessageBase(BaseModel):
    content: str
    sender: MessageSender
    platform: MessagePlatform
    metadata: Optional[str] = None


class MessageCreate(MessageBase):
    customer_id: int


class MessageRead(MessageBase):
    id: int
    customer_id: int
    is_read: bool
    created_at: datetime

    class Config:
        from_attributes = True
