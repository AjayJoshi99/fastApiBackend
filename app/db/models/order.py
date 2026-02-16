from sqlalchemy import Column, Integer, DateTime, Numeric, ForeignKey, func
from sqlalchemy.orm import relationship
from app.db.database_connection import Base


class Order(Base):
    __tablename__ = "orders"

    order_id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customer.customer_id"))
    store_id = Column(Integer, ForeignKey("store.store_id"))
    order_date = Column(DateTime, server_default=func.now())
    total_amount = Column(Numeric(12, 2), default=0)

    customer = relationship("Customer", back_populates="orders")
    store = relationship("Store", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")