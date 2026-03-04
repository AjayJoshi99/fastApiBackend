import pytest
import os
from fastapi.testclient import TestClient
from app.main import app
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import create_engine
from app.db.database_connection import get_db, Base
from app.utils.sql_helpers.db_seed import seed_db

# python -m pytest tests/test_SQL.py -v -W ignore
DATABASE_URL = "sqlite:///test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_and_teardown_db():
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        seed_db(db)
        
    def override_get_db():
        db = SessionLocal()
        try:
            yield db
        finally:
            db.close()
            
    app.dependency_overrides[get_db] = override_get_db

    yield 

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)
    engine.dispose()
    
    if os.path.exists("test.db"):
        os.remove("test.db")
    print("Database cleaned up.")


def test_testing_route():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == { 'message' : 'App works fine'} 


def test_create_customer():
    response = client.post("/api/v1/customers", json = { "customer_name": "testUser", "contact_info": "Ahemdabad", "phone_number": "9876543210", "email": "test@gmail.com" })
    assert response.status_code == 200
    result = response.json()
    assert result['customer_name'] == "testUser"
    assert result['phone_number'] == "9876543210"


def test_get_customer():
    response = client.get("/api/v1/customers")
    assert response.status_code == 200
    result = response.json()
    assert result[0]['customer_name'] == "Charlie Brown"
    assert result[1]['customer_name'] == "Lucy Van" 
    assert result[2]['customer_name'] == "Linus Van"
    assert result[3]['customer_name'] == "Snoopy Dog"


def test_get_store():
    response = client.get("/api/v1/stores")
    assert response.status_code == 200
    result = response.json()
    assert result[0]['store_name'] == "Downtown Store"
    assert result[1]['store_name'] == "Uptown Store"


def test_create_store():
    response = client.post("/api/v1/stores", json = {"store_name": "test Shop", "owner_name": "Test User", "email": "testing@gmail.com", "phone_number": "9879919024", "location": "Ahemdabad"})  
    assert response.status_code == 200
    result = response.json()
    assert result['store_name'] == "test Shop"


def test_insert_stores_inventory():
    store_id = 1
    response = client.post(f"/api/v1/stores/{store_id}/inventory", json={ "product_id": 1, "quantity": 100 })
    assert response.status_code == 200
    result = response.json()
    assert len(result) > 1
    assert result['quantity'] == 128


def test_get_stores_inventory():
    store_id = 1
    response = client.get(f"/api/v1/stores/{store_id}/inventory")
    assert response.status_code == 200
    result = response.json()
    assert len(result) == 4


def test_order():
    response = client.post("/api/v1/orders" , json = { "store_id": 2, "customer_id": 1,
                                                        "items": [
                                                            {
                                                            "product_id": 1,
                                                            "quantity": 1
                                                            }
                                                        ]
                                                    })
    assert  response.status_code == 200
    result = response.json()
    assert result['store_id'] == 2


def test_sales_per_store():
    response = client.get("/api/v1/sales-per-store")  
    assert response.status_code == 200
    result = response.json()
    assert len(result) == 2
    assert result[0]['store_name'] == "Downtown Store"
    assert result[0]['total_sales'] == 16200.0


def test_top_product():
    response = client.get("/api/v1/top-products")
    assert response.status_code == 200 
    result = response.json()
    assert len(result) > 1
    assert result[0]["product_name"] == "Laptop"


def test_inactive_customer():
    response = client.get("/api/v1/inactive-customers")
    assert response.status_code == 200
    result = response.json()
    assert result == []


def test_top_customer():
    response = client.get("/api/v1/top-customers")
    assert  response.status_code == 200
    result = response.json()
    assert len(result) > 1
    assert result[0]['customer_name'] == "Snoopy Dog"
    assert result[0]['total_spent'] == 4050


def test_low_stock():
    response = client.get("/api/v1/low-stock")
    assert  response.status_code == 200
    result = response.json()
    assert result == []


def test_supplier_revenue():
    response = client.get("/api/v1/supplier-revenue")
    assert response.status_code == 200
    result = response.json()
    assert len(result) > 1
    assert result[0]['supplier_name'] == "Acme Corp"
    assert result[0]['total_revenue'] == 12600


def test_order_rollback():
    data = {
            "store_id": 1,
            "customer_id": 1,
            "items": [
                {
                "product_id": 1,
                "quantity": 10
                }, 
            {
                "product_id": 1,
                "quantity": 29
                }
            ]
            }
    response = client.post("/api/v1/orders" , json = data)
    assert response.status_code == 400
    result = response.json()
    assert result['detail'] == "Insufficient stock for product 1"