from sqlalchemy.orm import Session
from fastapi import HTTPException
from decimal import Decimal
from app.utils.function_logging import log_function
from app.db.models.order import Order
from app.db.models.order_item import OrderItem
from app.db.models.inventory import Inventory
from app.repositories.order_repo import OrderRepository

class OrderService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = OrderRepository(self.db)

    @log_function
    def create_order(self, order_data):
        try:
            with self.db.begin():
                return self.repo.create_product_orders(order_data)
        except Exception:
            self.db.rollback()
            raise Exception("Failed to create order")