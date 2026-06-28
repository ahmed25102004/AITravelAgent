from pydantic import BaseModel, EmailStr
from typing import Optional, Dict, Any
from datetime import datetime


class CustomerBase(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    whatsapp_id: Optional[str] = None
    instagram_id: Optional[str] = None
    preferred_language: str = "en"
    preferences: Dict[str, Any] = {}


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(CustomerBase):
    pass


class CustomerRead(CustomerBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
