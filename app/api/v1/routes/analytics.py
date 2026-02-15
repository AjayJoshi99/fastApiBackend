from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.services.dsa_services.sql_services.analytics_service import (
    get_sales_per_store_service,
    get_top_products_service,
    get_inactive_customers_service,
    get_top_customers_service,
    get_low_stock_service,
    get_supplier_revenue_service
)
from app.api.v1.schemas.analytics_schema import (
    InactiveCustomer,
    SalesPerStore,
    TopProduct,
    CustomerSpend,
    LowStockProduct,
    SupplierRevenue
)

router = APIRouter()


@router.get("/sales-per-store", response_model=List[SalesPerStore])
def sales_per_store(db: Session = Depends(get_db)):
    return get_sales_per_store_service(db)


@router.get("/top-products", response_model=List[TopProduct])
def top_products(db: Session = Depends(get_db)):
    return get_top_products_service(db)


@router.get("/inactive-customers", response_model=List[InactiveCustomer])
def inactive_customers(db: Session = Depends(get_db)):
    return get_inactive_customers_service(db)



@router.get("/top-customers", response_model=List[CustomerSpend])
def top_customers(db: Session = Depends(get_db)):
    return get_top_customers_service(db)


@router.get("/low-stock", response_model=List[LowStockProduct])
def low_stock(db: Session = Depends(get_db)):
    return get_low_stock_service(db)


@router.get("/supplier-revenue", response_model=List[SupplierRevenue])
def supplier_revenue(db: Session = Depends(get_db)):
    return get_supplier_revenue_service(db)
