from fastapi.testclient import TestClient
from app.main import app

# python -m pytest tests/test_DSA.py -v -W ignore

client = TestClient(app)

# Test cases for GCD computation

def test_compute_gcd1():
    response = client.post("/api/v1/dsa/gcd", json={"num1": "onezero", "num2": "twozero"})
    assert response.status_code == 200
    assert response.json() == {"result": "onezero"}

def test_compute_gcd2():
    response = client.post("/api/v1/dsa/gcd", json={"num1": "twosix", "num2": "twofour"})
    assert response.status_code == 200
    assert response.json() == {"result": "two"}

def test_compute_gcd_invalid_input1():
    response = client.post("/api/v1/dsa/gcd", json={"num1": "twosix", "num2": "tw"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid input !!!"}

def test_compute_gcd_invalid_input2():
    response = client.post("/api/v1/dsa/gcd", json={"num1": "", "num2": "twozero"})
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid input it must not be empty!!!"}

# Test cases for Parentheses generation

def test_generate_parentheses1():
    response = client.post("/api/v1/dsa/parentheses", json={"n": 2})
    assert response.status_code == 200
    assert response.json() == {"combinations": ["(())", "()()"]}

def test_generate_parentheses2():
    response = client.post("/api/v1/dsa/parentheses", json={"n": 1})
    assert response.status_code == 200
    assert response.json() == {"combinations": ["()"]}

def test_generate_parentheses3():
    response = client.post("/api/v1/dsa/parentheses", json={"n": 0})
    assert response.status_code == 200
    assert response.json() == {"combinations": [""]}

def test_generate_parentheses_invalid_input():
    response = client.post("/api/v1/dsa/parentheses", json={"n": -1})
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid input it must not be non negetive and integer!!!"}

# Test cases for Anagram grouping

def test_group_anagram():
    response = client.post("/api/v1/dsa/anagrams", json={"words": ["eat", "tea", "tan", "ate", "nat", "bat"]})
    assert response.status_code == 200
    assert response.json() == {"groups": [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]}

def test_group_anagram_empty_input():
    response = client.post("/api/v1/dsa/anagrams", json={"words": []})
    assert response.status_code == 200
    assert response.json() == {"groups": []}