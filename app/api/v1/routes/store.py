from app.services.dsa_services.sql_services.order_service import create_order
from app.services.dsa_services.sql_services.inventory_service import add_inventory_service, list_inventory_by_store_service
from app.services.dsa_services.sql_services.customer_service import create_customer_service, list_customers_service
from app.api.v1.schemas.store import StoreCreate, StoreResponse, StoreResponse
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.dsa_services.sql_services.store_service import create_store_service, list_stores_service
from app.api.v1.schemas.customer_schema import CustomerCreate, CustomerResponse
from app.api.v1.schemas.inventory_schema import InventoryCreate, InventoryResponse
from app.api.v1.schemas.order import OrderCreate, OrderResponse

router = APIRouter()


@router.post("/v1/stores", response_model=StoreResponse)
def create_store(
    store: StoreCreate,      
    db: Session = Depends(get_db)
):
    return create_store_service(db, store)


@router.get("/v1/stores")
def get_stores(db: Session = Depends(get_db)):
    return list_stores_service(db)

@router.post("/v1/customers", response_model=CustomerResponse)
def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db)
):
    return create_customer_service(db, customer)     


@router.get("/v1/customers", response_model=list[CustomerResponse])
def get_customers(db: Session = Depends(get_db)):
    return list_customers_service(db)

@router.post(
    "/v1/stores/{store_id}/inventory",
    response_model=InventoryResponse
)
def add_inventory(
    store_id: int,
    data: InventoryCreate,
    db: Session = Depends(get_db)
):
    return add_inventory_service(db, store_id, data)


@router.get(
    "/v1/stores/{store_id}/inventory",
    response_model=list[InventoryResponse]
)
def get_inventory_by_store(
    store_id: int,
    db: Session = Depends(get_db)
):
    return list_inventory_by_store_service(db, store_id)


@router.post("", response_model=OrderResponse)
def place_order(order: OrderCreate, db: Session = Depends(get_db)):
    return create_order(db, order)