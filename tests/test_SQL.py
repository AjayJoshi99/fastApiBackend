from fastapi.testclient import TestClient
from app.main import app

# python -m pytest tests/test_SQL.py -v -W ignore

client = TestClient(app)

def test_get_customer():
    response = client.post("/api/v1/customers")
    assert response.status_code == 200
    assert response.json() == {
    "customer_id": 0,
    "customer_name": "string",
    "contact_info": "string",
    "phone_number": "string",
    "email": "string"
  }