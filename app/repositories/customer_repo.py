from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.db.models.customer import Customer


def create_customer(db, customer_data):
    try:
        customer = Customer(**customer_data.model_dump())
        db.add(customer)
        db.commit()
        db.refresh(customer)
        return customer

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Database constraint violated"
        )

def get_all_customers(db):
    return db.query(Customer).all()