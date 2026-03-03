from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.db.models.inventory import Inventory

class InventoryRepository:
    def __init__(self, db):
        self.db = db
    
    def get_inventory(self,  store_id, product_id):
        return self.db.query(Inventory).filter(
            Inventory.store_id == store_id,
            Inventory.product_id == product_id
        ).first()


    def create_inventory(self, store_id, data):
        try:
            inventory = Inventory(
                store_id=store_id,
                product_id=data.product_id,
                quantity=data.quantity
            )
            self.db.add(inventory)
            # self.db.commit()
            # self.db.refresh(inventory)
            return inventory

        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=400,
                detail="Inventory already exists for this product in store"
            )


    def update_inventory_quantity(self, inventory, quantity):
        inventory.quantity += quantity
        # self.db.commit()
        # self.db.refresh(inventory)
        return inventory

    def get_inventory_by_store(self, store_id):
        return self.db.query(Inventory).filter(
            Inventory.store_id == store_id
        ).all()