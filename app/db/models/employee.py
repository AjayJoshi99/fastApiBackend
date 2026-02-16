from sqlalchemy import Column, Integer, String, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db.database_connection import Base

class Employee(Base):
    __tablename__ = "employee"

    employee_id = Column(Integer, primary_key=True)
    employee_name = Column(String, nullable=False)
    position = Column(String, nullable=False)
    salary = Column(Numeric(10, 2), nullable=False)

    store_id = Column(Integer, ForeignKey("store.store_id"), nullable=False)
    store = relationship("Store", back_populates="employees")
