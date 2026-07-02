from pathlib import Path
from datetime import datetime

from playwright.sync_api import sync_playwright, expect


SCREENSHOT_DIR = Path("screenshots")
SCREENSHOT_DIR.mkdir(exist_ok=True)


def take_screenshot(page, test_name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = SCREENSHOT_DIR / f"{test_name}_{timestamp}.png"
    page.screenshot(path=str(screenshot_path), full_page=True)
    return screenshot_path


def test_valid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
        expect(page.locator(".title")).to_have_text("Products")

        take_screenshot(page, "valid_login_success")

        browser.close()


def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "wrong_user")
        page.fill("#password", "wrong_password")
        page.click("#login-button")

        error_message = page.locator("[data-test='error']")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("Username and password do not match")

        take_screenshot(page, "invalid_login_error")

        browser.close()