import requests
import pytest

def test_status_code():
  response = requests.get("https://fakestoreapi.com/products/categories")
  assert response.status_code == 200 
  
def test_quantity():
  response = requests.get("https://fakestoreapi.com/products/categories")
  data = response.json()
  assert len(data) == 4
  
def test_electronics():
  response = requests.get("https://fakestoreapi.com/products/categories")
  data = response.json()
  assert "electronics" in data
  
def test_menscl():
  response = requests.get("https://fakestoreapi.com/products/categories")
  data = response.json()
  assert "men's clothing" in data
