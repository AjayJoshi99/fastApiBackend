from sqlalchemy.orm import Session
from app.db.models.inventory import Inventory
from app.db.models.product import Product
from app.db.models.order import Order
from app.db.models.order_item import OrderItem


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_order(self, customer_id: int, store_id: int):
        order = Order(customer_id=customer_id, store_id=store_id)
        self.db.add(order)
        self.db.flush()
        return order

    def get_inventory(self, store_id: int, product_id: int):
        return self.db.query(Inventory).filter_by(
            store_id=store_id,
            product_id=product_id
        ).first()

    def reduce_stock(self, inventory, quantity):
        inventory.quantity -= quantity

    def create_order_item(self, order_id, product_id, quantity):
        item = OrderItem(
            order_id=order_id,
            product_id=product_id,
            quantity=quantity
        )
        self.db.add(item)

    def get_product(self, product_id: int):
        return self.db.query(Product).filter_by(product_id=product_id).first()