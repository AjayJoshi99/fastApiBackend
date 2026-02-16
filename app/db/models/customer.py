from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.database_connection import Base

class Customer(Base):
    __tablename__ = "customer"

    customer_id = Column(Integer, primary_key=True)
    customer_name = Column(String, nullable=False)
    contact_info = Column(String)
    phone_number = Column(String)
    email = Column(String)

    orders = relationship("Order", back_populates="customer")