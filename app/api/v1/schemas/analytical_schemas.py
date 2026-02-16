from pydantic import BaseModel
from typing import List


class SalesPerStore(BaseModel):
    store_id: int
    store_name: str
    total_sales: float


class TopProduct(BaseModel):
    product_id: int
    product_name: str
    total_quantity_sold: int


class CustomerSpend(BaseModel):
    customer_id: int
    customer_name: str
    total_spent: float


class LowStockProduct(BaseModel):
    product_id: int
    product_name: str
    store_id: int
    store_name: str
    quantity: int


class SupplierRevenue(BaseModel):
    supplier_id: int
    supplier_name: str
    total_revenue: float

class InactiveCustomer(BaseModel):
    customer_id: int
    customer_name: str
    email: str | None = None
    phone_number: str | None = None

    class Config:
        from_attributes = True