from sqlalchemy import (
    Column, Integer, String,
    DateTime,
)
from app.db.database_connection import Base
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.models.employee import Employee
from app.db.models.inventory import Inventory
from app.db.models.order import Order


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
