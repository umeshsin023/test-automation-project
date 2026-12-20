import pytest

from utils import config

pytestmark = pytest.mark.ui


def test_valid_login(login_page, inventory_page):
    login_page.login(config.STANDARD_USER, config.PASSWORD)
    assert inventory_page.is_logged_in()
    assert inventory_page.product_count() == 6


def test_invalid_password_shows_error(login_page):
    login_page.login(config.STANDARD_USER, "wrong_password")
    assert "do not match" in login_page.error_message()


def test_locked_out_user_cannot_login(login_page):
    login_page.login(config.LOCKED_USER, config.PASSWORD)
    assert "locked out" in login_page.error_message()


def test_empty_username_shows_error(login_page):
    login_page.login("", config.PASSWORD)
    assert "Username is required" in login_page.error_message()


def test_empty_password_shows_error(login_page):
    login_page.login(config.STANDARD_USER, "")
    assert "Password is required" in login_page.error_message()


def test_logout_returns_to_login_page(logged_in, login_page):
    logged_in.logout()
    assert login_page.is_on_login_page()
