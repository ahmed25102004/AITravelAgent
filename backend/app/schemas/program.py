from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import datetime


class ProgramBase(BaseModel):
    title: str
    description: Optional[str] = None
    destination: Optional[str] = None
    duration_days: Optional[int] = None
    price: Optional[float] = None
    price_currency: str = "USD"
    type: Optional[str] = None
    max_people: Optional[int] = None
    includes: List[Any] = []
    excludes: List[Any] = []
    images: List[Any] = []
    is_active: bool = True


class ProgramCreate(ProgramBase):
    pass


class ProgramUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    destination: Optional[str] = None
    duration_days: Optional[int] = None
    price: Optional[float] = None
    price_currency: Optional[str] = None
    type: Optional[str] = None
    max_people: Optional[int] = None
    includes: Optional[List[Any]] = None
    excludes: Optional[List[Any]] = None
    images: Optional[List[Any]] = None
    is_active: Optional[bool] = None


class ProgramRead(ProgramBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
