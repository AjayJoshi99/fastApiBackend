from pydantic import BaseModel, Field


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
