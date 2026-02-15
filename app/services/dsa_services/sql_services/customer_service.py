from app.repositories.customer_repo import create_customer, get_all_customers
from app.utils.function_logging import log_function


@log_function
def create_customer_service(db, customer_data):
    # Add business rules later if needed
    return create_customer(db, customer_data)


@log_function
def list_customers_service(db):
    return get_all_customers(db)