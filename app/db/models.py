from sqlalchemy import (
    Column, Integer, String, ForeignKey,
    DateTime, CheckConstraint, UniqueConstraint, Numeric
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.base import Base


class Store(Base):
    __tablename__ = "store"

    store_id = Column(Integer, primary_key=True)
    store_name = Column(String, nullable=False)
    owner_name = Column(String, nullable=False)
    email = Column(String)
    phone_number = Column(String)
    location = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    employees = relationship("Employee", back_populates="store")
    inventory = relationship("Inventory", back_populates="store")
    orders = relationship("Order", back_populates="store")


class Supplier(Base):
    __tablename__ = "supplier"

    supplier_id = Column(Integer, primary_key=True)
    supplier_name = Column(String, nullable=False)
    contact_info = Column(String)
    phone_number = Column(String)

    products = relationship("Product", back_populates="supplier")


class Customer(Base):
    __tablename__ = "customer"

    customer_id = Column(Integer, primary_key=True)
    customer_name = Column(String, nullable=False)
    contact_info = Column(String)
    phone_number = Column(String)
    email = Column(String)

    orders = relationship("Order", back_populates="customer")


class Product(Base):
    __tablename__ = "product"

    product_id = Column(Integer, primary_key=True)
    product_name = Column(String, nullable=False)

    # ✅ MONEY SAFE TYPE
    price = Column(Numeric(10, 2), nullable=False)

    supplier_id = Column(Integer, ForeignKey("supplier.supplier_id"), nullable=False)

    supplier = relationship("Supplier", back_populates="products")
    inventory = relationship("Inventory", back_populates="product")


class Employee(Base):
    __tablename__ = "employee"

    employee_id = Column(Integer, primary_key=True)
    employee_name = Column(String, nullable=False)
    position = Column(String, nullable=False)
    salary = Column(Numeric(10, 2), nullable=False)

    store_id = Column(Integer, ForeignKey("store.store_id"), nullable=False)
    store = relationship("Store", back_populates="employees")


class Inventory(Base):
    __tablename__ = "inventory"

    inventory_id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("product.product_id"), nullable=False)
    store_id = Column(Integer, ForeignKey("store.store_id"), nullable=False)
    quantity = Column(Integer, nullable=False)

    __table_args__ = (
        CheckConstraint("quantity >= 0", name="check_quantity_non_negative"),
        UniqueConstraint("store_id", "product_id", name="unique_store_product")
    )

    product = relationship("Product", back_populates="inventory")
    store = relationship("Store", back_populates="inventory")


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customer.customer_id"))
    store_id = Column(Integer, ForeignKey("store.store_id"))
    order_date = Column(DateTime, server_default=func.now())

    # ✅ MONEY SAFE TYPE
    total_amount = Column(Numeric(12, 2), default=0)

    customer = relationship("Customer", back_populates="orders")
    store = relationship("Store", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")


class OrderItem(Base):
    __tablename__ = "order_items"

    order_item_id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey("orders.order_id"))
    product_id = Column(Integer, ForeignKey("product.product_id"))
    quantity = Column(Integer, nullable=False)

    unit_price = Column(Numeric(10, 2), nullable=False)
    line_total = Column(Numeric(12, 2), nullable=False)

    order = relationship("Order", back_populates="items")
    product = relationship("Product")
