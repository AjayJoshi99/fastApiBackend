from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.db.models.inventory import Inventory


def get_inventory(db, store_id, product_id):
    return db.query(Inventory).filter(
        Inventory.store_id == store_id,
        Inventory.product_id == product_id
    ).first()


def create_inventory(db, store_id, data):
    try:
        inventory = Inventory(
            store_id=store_id,
            product_id=data.product_id,
            quantity=data.quantity
        )
        db.add(inventory)
        db.commit()
        db.refresh(inventory)
        return inventory

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Inventory already exists for this product in store"
        )


def update_inventory_quantity(db, inventory, quantity):
    inventory.quantity += quantity
    db.commit()
    db.refresh(inventory)
    return inventory

def get_inventory_by_store(db, store_id):
    return db.query(Inventory).filter(
        Inventory.store_id == store_id
    ).all()