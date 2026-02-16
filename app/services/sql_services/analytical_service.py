from sqlalchemy.orm import Session
from app.utils.function_logging import log_function
from app.repositories.analytical_repo import AnalyticalRepository

class AnalyticalService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = AnalyticalRepository(self.db)

    @log_function
    def get_sales_per_store_service(self):
        return self.repo.sales_per_store()

    @log_function
    def get_top_products_service(self):
        return self.repo.top_products()

    @log_function
    def get_inactive_customers_service(self ):
        return self.repo.inactive_customers()

    @log_function
    def get_top_customers_service(self):
        return self.repo.top_customers()

    @log_function
    def get_low_stock_service(self):
        return self.repo.low_stock()

    @log_function
    def get_supplier_revenue_service(self):
        return self.repo.supplier_revenue()