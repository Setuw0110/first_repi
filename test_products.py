import requests 
import pytest 

@pytest.fixture
def product():
  response = requests.get("https://fakestoreapi.com/products/1")
  return response.json()

def test_status_code():
  response = requests.get("https://fakestoreapi.com/products/1")
  assert response.status_code == 200

def test_id(product):
    assert product["id"] == 1 
  
@pytest.fixture
def products():
  response = requests.get("https://fakestoreapi.com/products")
  return response.json()
  
def test_price(products):
  for product in products:
    assert product["price"] > 0
    
def test_rate(products):
    for product in products:
      assert product["rating"]["rate"] > 0
    