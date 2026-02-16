from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.database_connection import Base

class Supplier(Base):
    __tablename__ = "supplier"

    supplier_id = Column(Integer, primary_key=True)
    supplier_name = Column(String, nullable=False)
    contact_info = Column(String)
    phone_number = Column(String)

    products = relationship("Product", back_populates="supplier")
