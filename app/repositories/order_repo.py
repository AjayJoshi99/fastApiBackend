from decimal import Decimal
from fastapi import HTTPException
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
    
    def create_product_orders(self, order_data ): 
            try : 
                total_amount = Decimal("0.00")
                order_items_db = []

                for item in order_data.items:
                    inventory = (
                        self.db.query(Inventory)
                        .filter(
                            Inventory.store_id == order_data.store_id,
                            Inventory.product_id == item.product_id
                        )
                        .with_for_update()
                        .first()
                    )

                    if not inventory:
                        raise HTTPException(
                            status_code=404,
                            detail=f"Product {item.product_id} not found in store"
                        )

                    if inventory.quantity < item.quantity:
                        raise HTTPException(
                            status_code=400,
                            detail=f"Insufficient stock for product {item.product_id}"
                        )

                    product = inventory.product  # no extra query

                    price = Decimal(str(product.price))
                    quantity = Decimal(item.quantity)

                    line_total = price * quantity

                    line_total = price * quantity
                    total_amount += line_total

                    inventory.quantity -= item.quantity

                    order_items_db.append({
                        "product_id": item.product_id,
                        "quantity": item.quantity,
                        "unit_price": price,
                        "line_total": line_total
                    })

                order = Order(
                    store_id=order_data.store_id,
                    customer_id=order_data.customer_id,
                    total_amount=total_amount
                )

                self.db.add(order)
                self.db.flush()

                for item in order_items_db:
                    self.db.add(OrderItem(
                        order_id=order.order_id,
                        product_id=item["product_id"],
                        quantity=item["quantity"],
                        unit_price=item["unit_price"],
                        line_total=item["line_total"]
                    ))

                # self.db.commit()
                # self.db.refresh(order)

                return order
            except HTTPException as e:
                self.db.rollback()
                raise e