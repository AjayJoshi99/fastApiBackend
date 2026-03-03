from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from app.db.models.customer import Customer

class CustomerRepository:
    def __init__(self, db):
        self.db = db

    def create_customer(self, customer_data):
        try:
            customer = Customer(**customer_data.model_dump())
            self.db.add(customer)
            # self.db.commit()
            # self.db.refresh(customer)
            return customer

        except IntegrityError:
            self.db.rollback()
            raise HTTPException(
                status_code=400,
                detail="Database constraint violated"
            )

    def get_all_customers(self):
        return self.db.query(Customer.customer_id, Customer.customer_name, Customer.contact_info, Customer.email, Customer.phone_number).all()