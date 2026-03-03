from sqlite3 import IntegrityError
from app.db.models.store import Store
from fastapi import HTTPException

class StoreRepository:
    def __init__(self, db):
        self.db = db

    def create_store(self, store_data):
        try:
            store = Store(**store_data.model_dump())
            self.db.add(store)
            # self.db.commit()
            # self.db.refresh(store)
            self.db.flush()  
            return store

        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=400,
                detail="Database constraint violated"
            )


    def get_all_stores(self):
        return self.db.query(Store).all()


    def get_store_by_name_location(self, name, location):
        return self.db.query(Store).filter(
            Store.store_name == name,
            Store.location == location
        ).first()