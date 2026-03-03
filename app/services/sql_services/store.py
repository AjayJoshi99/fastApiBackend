from fastapi import HTTPException
from app.repositories.store_repo import StoreRepository
from app.utils.function_logging import log_function

class StoreService:
    def __init__(self, db):
        self.db = db
        self.repo = StoreRepository(self.db)

    @log_function
    def create_store_service(self, store_data):
        try : 
            with self.db.begin():
                existing = self.repo.get_store_by_name_location(
                    store_data.store_name,
                    store_data.location
                )

                if existing:
                    raise HTTPException(
                        status_code=400,
                        detail="Store already exists at this location"
                    )

                return self.repo.create_store(store_data)
        except Exception as e:
            self.db.rollback()
            raise e
    

    @log_function
    def list_stores_service(self):
        return self.repo.get_all_stores()