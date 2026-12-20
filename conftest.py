"""Shared pytest fixtures and hooks."""
import base64
import os
import re

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils import config
from utils.api_client import BookerClient

SCREENSHOT_DIR = os.path.join("reports", "screenshots")


# ---------- UI fixtures ----------
@pytest.fixture
def driver():
    options = Options()
    if config.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    # Selenium Manager (built into Selenium 4.6+) downloads the matching driver automatically.
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).load()


@pytest.fixture
def inventory_page(driver):
    return InventoryPage(driver)


@pytest.fixture
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture
def logged_in(login_page, inventory_page):
    """Log in as the standard user and return the inventory page."""
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    assert inventory_page.is_logged_in()
    return inventory_page


# ---------- API fixtures ----------
@pytest.fixture(scope="session")
def api():
    return BookerClient()


@pytest.fixture(scope="session")
def auth_token(api):
    response = api.create_token()
    assert response.status_code == 200
    token = response.json().get("token")
    assert token, "Auth endpoint did not return a token"
    return token


@pytest.fixture
def booking_payload():
    return {
        "firstname": "Jane",
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-15"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(api, auth_token, booking_payload):
    """Create a booking for a test and clean it up afterwards."""
    response = api.create_booking(booking_payload)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield booking_id
    api.delete_booking(booking_id, auth_token)


# ---------- Screenshot on failure ----------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        return

    os.makedirs(SCREENSHOT_DIR, exist_ok=True)
    safe_name = re.sub(r"[^\w\-.]", "_", item.nodeid)
    path = os.path.join(SCREENSHOT_DIR, f"{safe_name}.png")
    browser.save_screenshot(path)

    try:
        from pytest_html import extras

        with open(path, "rb") as image:
            encoded = base64.b64encode(image.read()).decode("utf-8")
        report.extras = getattr(report, "extras", []) + [extras.image(encoded)]
    except ImportError:
        pass
