from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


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

    
class OrderItemCreate(BaseModel):
    product_id: int = Field(..., gt=0)
    quantity: int = Field(..., gt=0)


class OrderCreate(BaseModel):
    store_id: int = Field(..., gt=0)
    customer_id: int = Field(..., gt=0)
    items: List[OrderItemCreate]


class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int
    unit_price: Decimal
    line_total: Decimal

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int = Field(alias="order_id")
    store_id: int
    customer_id: int
    total_amount: Decimal
    created_at: datetime = Field(alias="order_date")
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True
        populate_by_name = True


class InventoryCreate(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class InventoryResponse(BaseModel):
    inventory_id: int
    store_id: int
    product_id: int
    quantity: int

    class Config:
        from_attributes = True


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