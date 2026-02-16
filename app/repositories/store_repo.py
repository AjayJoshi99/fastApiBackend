from sqlite3 import IntegrityError
from app.db.models.store import Store
from fastapi import HTTPException


def create_store(db, store_data):
    try:
        store = Store(**store_data.model_dump())
        db.add(store)
        db.commit()
        db.refresh(store)
        return store

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Database constraint violated"
        )


def get_all_stores(db):
    return db.query(Store).all()


def get_store_by_name_location(db, name, location):
    return db.query(Store).filter(
        Store.store_name == name,
        Store.location == location
    ).first()