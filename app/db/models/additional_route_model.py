from sqlalchemy import Column, String, Numeric, Integer
from app.db.database_connection import Base

class SystemLogMetadata(Base):
    __tablename__ = "systemLogs"

    unique_id = Column(Integer, primary_key=True)
    execution_time = Column(Numeric(20, 10), nullable=False)
    run_type = Column(String, nullable=False)
    timestamp = Column(String, nullable=False)