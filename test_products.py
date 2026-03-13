import requests 
import pytest 

def test_status_code():
  response = requests.get("https://fakestoreapi.com/products/1")
  assert response.status_code == 200
  
def test_id():
  response = requests.get("https://fakestoreapi.com/products/1")
  data = response.json()
  assert data["id"] == 1 
  
def test_price():
  response = requests.get("https://fakestoreapi.com/products")
  data = response.json()
  for product in data:
    assert product["price"] > 0
    
def test_rate():
  response = requests.get("https://fakestoreapi.com/products")
  data = response.json()
  for product in data:
    assert product["rating"]["rate"] > 0
    