from http.client import HTTPException
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.database_connection import get_db
from app.services.sql_services.analytical_service import AnalyticalService
from app.api.v1.schemas.analytical_schemas import (
    SalesPerStore,
    TopProduct,
    InactiveCustomer,
    CustomerSpend,
    LowStockProduct,
    SupplierRevenue
)

router = APIRouter()


@router.get("/sales-per-store", response_model=List[SalesPerStore])
def sales_per_store(db: Session = Depends(get_db)):
    service = AnalyticalService(db)
    result = service.get_sales_per_store_service()
    return result


@router.get("/top-products", response_model=List[TopProduct])
def top_products(db: Session = Depends(get_db)):
    service = AnalyticalService(db)
    result = service.get_top_products_service()
    return result


@router.get("/inactive-customers", response_model=List[InactiveCustomer])
def inactive_customers(db: Session = Depends(get_db)):
    service = AnalyticalService(db)
    result = service.get_inactive_customers_service()
    return result


@router.get("/top-customers", response_model=List[CustomerSpend])
def top_customers(db: Session = Depends(get_db)):
    service = AnalyticalService(db)
    result = service.get_top_customers_service()
    return result


@router.get("/low-stock", response_model=List[LowStockProduct])
def low_stock(db: Session = Depends(get_db)):
    service = AnalyticalService(db)
    result = service.get_low_stock_service()
    return result


@router.get("/supplier-revenue", response_model=List[SupplierRevenue])
def supplier_revenue(db: Session = Depends(get_db)):
    service = AnalyticalService(db)
    return service.get_supplier_revenue_service()