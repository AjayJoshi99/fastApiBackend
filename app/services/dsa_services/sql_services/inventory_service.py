from fastapi import HTTPException
from app.db.models import Store, Product
from app.utils.function_logging import log_function
from app.repositories.inventory_repo import (
    get_inventory,
    create_inventory,
    get_inventory_by_store,
    update_inventory_quantity
)


@log_function
def add_inventory_service(db, store_id, data):
    # Validate store exists
    store = db.query(Store).get(store_id)
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")

    # Validate product exists
    product = db.query(Product).get(data.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    # Check existing inventory
    inventory = get_inventory(db, store_id, data.product_id)

    if inventory:
        return update_inventory_quantity(db, inventory, data.quantity)

    return create_inventory(db, store_id, data)


@log_function
def list_inventory_by_store_service(db, store_id):
    store = db.query(Store).get(store_id)
    if not store:
        raise HTTPException(status_code=404, detail="Store not found")

    return get_inventory_by_store(db, store_id)