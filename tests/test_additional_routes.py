import asyncio
import time
import pytest
import httpx
import math
from fastapi.testclient import TestClient
from app.main import app

# python -m pytest tests/test_additional_routes.py -v -W ignore

client = TestClient(app)

def test_compute_multiprocessing():
    response = client.get("/api/v1/compute/primes/100000")
    assert response.status_code == 200
    data = response.json()
    assert data['total_prime'] == 9592


def test_message_multithreading():
    data = {
        "message" : ["hello, message 1", "hello, message 2", "hello, message 3", "hello, message 4", "hello, message 5"]
    }
    response = client.post("/api/v1/logs/append-threaded", json=data)
    assert response.status_code == 200
    data = response.json()
    assert data['no_of_messasge'] == 5


def test_create_file():
    response = client.get("/api/v1/logs/create")
    assert response.status_code == 200 
    # assert response.json() == {"message" : "File created successfully"}  # if file do not exists then use this
    # assert response.json() == {'message': 'File already exists'} # if file exists then use this


def test_append_message():
    data = {"message": "This is testing message"}
    response = client.post("/api/v1/logs/append", json = data)
    assert response.status_code == 200


def test_read_log():
    response = client.get("/api/v1/logs/read")
    assert response.status_code == 200
    data = response.json()
    # assert True == (len(data)>0)  # make sure we have data in log file 


def test_async_simulation_time():
    start = time.perf_counter()

    for _ in range(3):
        response = client.get("/api/v1/simulation/async-wait")
        assert response.status_code == 200

    finish = time.perf_counter()
    total_time = finish - start

    assert total_time < 15  # Should be less than 15 seconds due to async nature


def test_sync_simulation_time():
    start = time.perf_counter()

    for _ in range(5):
        response = client.get("/api/v1/simulation/sync-wait")
        assert response.status_code == 200

    finish = time.perf_counter()
    total_time = finish - start

    assert total_time >= 15