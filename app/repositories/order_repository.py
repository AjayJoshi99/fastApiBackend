from sqlalchemy.orm import Session
from app.db.models import Order, OrderItem, Inventory, Product


class OrderRepository:

    def create_order(self, db: Session, customer_id: int, store_id: int):
        order = Order(customer_id=customer_id, store_id=store_id)
        db.add(order)
        db.flush()
        return order

    def get_inventory(self, db: Session, store_id: int, product_id: int):
        return db.query(Inventory).filter_by(
            store_id=store_id,
            product_id=product_id
        ).first()

    def reduce_stock(self, inventory, quantity):
        inventory.quantity -= quantity

    def create_order_item(self, db: Session, order_id, product_id, quantity):
        item = OrderItem(
            order_id=order_id,
            product_id=product_id,
            quantity=quantity
        )
        db.add(item)

    def get_product(self, db: Session, product_id: int):
        return db.query(Product).filter_by(product_id=product_id).first()
