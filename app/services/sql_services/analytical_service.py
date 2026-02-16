from sqlalchemy.orm import Session
from app.utils.function_logging import log_function
from app.repositories.analytical_repo import (
    sales_per_store,
    top_products,
    inactive_customers,
    top_customers,
    low_stock,
    supplier_revenue
)

@log_function
def get_sales_per_store_service(db: Session):
    return sales_per_store(db)


@log_function
def get_top_products_service(db: Session):
    return top_products(db)


@log_function
def get_inactive_customers_service(db: Session):
    return inactive_customers(db)


@log_function
def get_top_customers_service(db: Session):
    return top_customers(db)


@log_function
def get_low_stock_service(db: Session):
    return low_stock(db)


@log_function
def get_supplier_revenue_service(db: Session):
    return supplier_revenue(db)