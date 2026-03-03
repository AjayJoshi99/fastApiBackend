from app.repositories.customer_repo import CustomerRepository
from app.utils.function_logging import log_function

class CustomerService:
    def __init__(self, db):
        self.db = db
        self.repo = CustomerRepository(self.db)

    @log_function
    def create_customer(self, customer_data):
        try : 
            with self.db.begin():
                return self.repo.create_customer(customer_data)
        except Exception as e:
            self.db.rollback()
            raise e

    @log_function
    def get_all_customers(self):
        return self.repo.get_all_customers()