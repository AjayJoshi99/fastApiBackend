from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database_connection import Base

class Product(Base):
    __tablename__ = "product"

    product_id = Column(Integer, primary_key=True)
    product_name = Column(String, nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    supplier_id = Column(Integer, ForeignKey("supplier.supplier_id"), nullable=False)

    supplier = relationship("Supplier", back_populates="products")
    inventory = relationship("Inventory", back_populates="product")