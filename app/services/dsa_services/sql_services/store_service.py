from fastapi import HTTPException
from app.repositories.store_repo import create_store, get_all_stores, get_store_by_name_location
from app.utils.function_logging import log_function



@log_function
def create_store_service(db, store_data):
    existing = get_store_by_name_location(
        db,
        store_data.store_name,
        store_data.location
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Store already exists at this location"
        )

    return create_store(db, store_data)


@log_function
def list_stores_service(db):
    return get_all_stores(db)
