import time
import pytest
from fastapi.testclient import TestClient
from app.main import app

# python -m pytest tests/test_additional_routes.py -v -W ignore

client = TestClient(app)

pytest.fixture(autouse=True)
def timing():
    start = time.perf_counter()
    yield 
    finish = time.perf_counter()

    print("Total execution time : ", finish-start)

def test_blocking_simulation():
    response1 = client.get("/api/v1/simulation/sync-wait")
    response2 = client.get("/api/v1/simulation/sync-wait")
    response3 = client.get("/api/v1/simulation/sync-wait")
    response4 = client.get("/api/v1/simulation/sync-wait")
    response5 = client.get("/api/v1/simulation/sync-wait")
    
    assert response2.status_code == 200
    assert response3.status_code == 200
    assert response4.status_code == 200
    assert response5.status_code == 200
    # responses = []
    # count = 5
    # while count : 
    #     response = client.get("/api/v1/simulation/sync-wait")
    #     responses.append(response)

    # for response in responses:
    #     assert response.status_code == 200


