import requests 
import pytest

def test_login():
    payload = {
      "username": "mor_2314",
      "password": "83r5^_"
    }
    response = requests.post("https://fakestoreapi.com/auth/login", json=payload)
    data = response.json()
    assert response.status_code in [200, 201] 
    assert "token" in data 
    assert len(data["token"]) > 0
    