from fastapi import HTTPException
from app.db.models.store  import Store
from app.db.models.product import Product
from app.utils.function_logging import log_function
from app.repositories.inventory_repo import InventoryRepository

class InventoryService:
    def __init__(self, db):
        self.db = db
        self.repo = InventoryRepository(self.db)

    @log_function
    def add_inventory_service(self,  store_id, data):
        try : 
            with self.db.begin():
                store = self.db.query(Store).get(store_id)
                if not store:
                    raise HTTPException(status_code=404, detail="Store not found")

                product = self.db.query(Product).get(data.product_id)
                if not product:
                    raise HTTPException(status_code=404, detail="Product not found")

                inventory = self.repo.get_inventory(store_id, data.product_id)

                if inventory:
                    return self.repo.update_inventory_quantity(inventory, data.quantity)

                return self.repo.create_inventory(store_id, data)
        except Exception as e:
            self.db.rollback()
            raise e

    @log_function
    def list_inventory_by_store_service(self, store_id):
        store = self.db.query(Store).get(store_id)
        if not store:
            raise HTTPException(status_code=404, detail="Store not found")

        return self.repo.get_inventory_by_store(store_id)