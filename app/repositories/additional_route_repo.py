from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.db.models.additional_route_model import SystemLogMetadata
from app.db.database_connection import get_db

class AdditionalRouteRepo():
    def __init__(self, db : Session):
        self.db = db

    def add_log(self, execution: float, type: str, timestamp : str):
        try: 
            log = SystemLogMetadata(execution_time=execution, run_type= type, timestamp=timestamp)
            self.db.add(log) 
            self.db.commit()
        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=400,
                detail="Database constraint violated"
            )