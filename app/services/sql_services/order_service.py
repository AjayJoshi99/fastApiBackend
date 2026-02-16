from sqlalchemy.orm import Session
from fastapi import HTTPException
from decimal import Decimal
from app.utils.function_logging import log_function
from app.db.models.order import Order
from app.db.models.order_item import OrderItem
from app.db.models.inventory import Inventory


@log_function
def create_order(db: Session, order_data):
    try:
        total_amount = Decimal("0.00")
        order_items_db = []

        for item in order_data.items:
            inventory = (
                db.query(Inventory)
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

        db.add(order)
        db.flush()

        for item in order_items_db:
            db.add(OrderItem(
                order_id=order.order_id,
                product_id=item["product_id"],
                quantity=item["quantity"],
                unit_price=item["unit_price"],
                line_total=item["line_total"]
            ))

        db.commit()
        db.refresh(order)

        return order

    except Exception:
        db.rollback()
        raise