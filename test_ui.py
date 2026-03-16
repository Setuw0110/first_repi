from playwright.sync_api import sync_playwright
import pytest 

@pytest.mark.parametrize("username, password, expected, selector", [
  ("tomsmith", "SuperSecretPassword!", "You logged into a secure area!", ".flash.success"),
  ("tomsmith", "wrongpassword", "Your password is invalid!", ".flash.error"), 
], ids=["1", "2"])

def test_open_login(username, password, expected, selector):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  
        page = browser.new_page()
        page.goto("https://the-internet.herokuapp.com/login")
        page.fill("#username", username)   
        page.fill("#password", password)
        page.click("button[type='submit']")  
        page.wait_for_selector(selector) 
        
        assert expected in page.locator(selector).inner_text()
        browser.close()
