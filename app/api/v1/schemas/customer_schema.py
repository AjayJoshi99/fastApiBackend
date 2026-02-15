from pydantic import BaseModel, Field
from typing import Optional


class CustomerCreate(BaseModel):
    customer_name: str = Field(..., min_length=2, max_length=100)
    contact_info: Optional[str] = None
    phone_number: Optional[str] = Field(None, min_length=10, max_length=15)
    email: Optional[str] = None


class CustomerResponse(BaseModel):
    customer_id: int
    customer_name: str
    contact_info: Optional[str]
    phone_number: Optional[str]
    email: Optional[str]

    class Config:
        from_attributes = True
