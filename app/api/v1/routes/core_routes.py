from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.sql_services.order_service import OrderService
from app.services.sql_services.inventory_service import InventoryService
from app.services.sql_services.customer_service import CustomerService
from app.api.v1.schemas.store import StoreCreate, StoreResponse, StoreResponse
from app.db.database_connection import get_db
from app.services.sql_services.store import StoreService
from app.api.v1.schemas.customer import CustomerCreate, CustomerResponse
from app.api.v1.schemas.inventory import InventoryCreate, InventoryResponse
from app.api.v1.schemas.order import OrderCreate, OrderResponse

router = APIRouter()


@router.post("/stores", response_model=StoreResponse)
def create_store(
    store: StoreCreate,      
    db: Session = Depends(get_db)
):
    store_service = StoreService(db)
    return store_service.create_store_service(store)


@router.get("/stores")
def get_stores(db: Session = Depends(get_db)):
    store_service = StoreService(db)
    return store_service.list_stores_service()

@router.post("/customers", response_model=CustomerResponse)
def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):
    customer_service = CustomerService(db)
    return customer_service.create_customer(customer)     

@router.get("/customers", response_model=list[CustomerResponse])
def get_customers(db: Session = Depends(get_db)):
    customer_service = CustomerService(db)
    return customer_service.get_all_customers()

@router.post(
    "/stores/{store_id}/inventory",
    response_model=InventoryResponse
)
def add_inventory(
    store_id: int,
    data: InventoryCreate,
    db: Session = Depends(get_db)
):
    inventory_service = InventoryService(db)
    return inventory_service.add_inventory_service(store_id, data)


@router.get(
    "/stores/{store_id}/inventory",
    response_model=list[InventoryResponse]
)
def get_inventory_by_store(
    store_id: int,
    db: Session = Depends(get_db)
):  
    inventory_service = InventoryService(db)
    return inventory_service.list_inventory_by_store_service(store_id)


@router.post("/orders", response_model=OrderResponse)
def place_order(order: OrderCreate, db: Session = Depends(get_db)):
    order_service = OrderService(db)
    return order_service.create_order(order)