from sqlalchemy.orm import Session
from app.repositories.additional_route_repo import AdditionalRouteRepo

class logService():
    def __init__(self, db : Session):
        self.db = db
        self.repo = AdditionalRouteRepo(db)

    def log_service(self, time, message, date):
        try : 
            with self.db.begin() : 
                self.repo.add_log(time,  message, date)
        except :
            self.db.rollback()