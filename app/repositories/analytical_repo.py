from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.models.store import Store
from app.db.models.order import Order
from app.db.models.order_item import OrderItem
from app.db.models.product import Product
from app.db.models.customer import Customer
from app.db.models.inventory import Inventory
from app.db.models.supplier import Supplier


def sales_per_store(db: Session):
    return (
        db.query(
            Store.store_id,
            Store.store_name,
            func.coalesce(func.sum(Order.total_amount), 0).label("total_sales")
        )
        .join(Order, Order.store_id == Store.store_id, isouter=True)
        .group_by(Store.store_id)
        .all()
    )


def top_products(db: Session, limit: int = 5):
    return (
        db.query(
            Product.product_id,
            Product.product_name,
            func.coalesce(func.sum(OrderItem.quantity), 0).label("total_quantity_sold")
        )
        .join(OrderItem, OrderItem.product_id == Product.product_id, isouter=True)
        .group_by(Product.product_id)
        .order_by(func.sum(OrderItem.quantity).desc())
        .limit(limit)
        .all()
    )


def inactive_customers(db: Session):
    return (
        db.query(Customer)
        .filter(~Customer.orders.any())
        .all()
    )


def top_customers(db: Session, limit: int = 5):
    return (
        db.query(
            Customer.customer_id,
            Customer.customer_name,
            func.coalesce(func.sum(Order.total_amount), 0).label("total_spent")
        )
        .join(Order, Order.customer_id == Customer.customer_id)
        .group_by(Customer.customer_id)
        .order_by(func.sum(Order.total_amount).desc())
        .limit(limit)
        .all()
    )


def low_stock(db: Session, threshold: int = 10):
    return (
        db.query(
            Inventory.inventory_id,
            Inventory.quantity,
            Inventory.store_id,
            Store.store_name,
            Inventory.product_id,
            Product.product_name
        )
        .join(Store, Store.store_id == Inventory.store_id)
        .join(Product, Product.product_id == Inventory.product_id)
        .filter(Inventory.quantity < threshold)
        .all()
    )


def supplier_revenue(db: Session):
    return (
        db.query(
            Supplier.supplier_id,
            Supplier.supplier_name,
            func.coalesce(func.sum(OrderItem.quantity * Product.price), 0).label("total_revenue")
        )
        .join(Product, Product.supplier_id == Supplier.supplier_id)
        .join(OrderItem, OrderItem.product_id == Product.product_id, isouter=True)
        .group_by(Supplier.supplier_id)
        .all()
    )