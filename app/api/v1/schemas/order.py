from pydantic import BaseModel, Field
import random
from typing import List
from datetime import datetime
from decimal import Decimal
from app.api.v1.schemas.order_item import OrderItemCreate, OrderItemResponse


class OrderCreate(BaseModel):
    store_id: int =  random.randint(1, 2)
    customer_id: int = random.randint(1, 4)
    items: List[OrderItemCreate]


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