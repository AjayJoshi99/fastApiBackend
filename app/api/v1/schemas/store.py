from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class StoreCreate(BaseModel):
    store_name: str
    owner_name: str
    email: Optional[str] = None
    phone_number: Optional[str] = None
    location: str


class StoreResponse(BaseModel):
    store_id: int
    store_name: str
    owner_name: str
    email: Optional[str]
    phone_number: Optional[str]
    location: str
    created_at: datetime

    class Config:
        from_attributes = True