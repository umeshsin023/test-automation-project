import pytest

pytestmark = pytest.mark.ui

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def test_add_single_item_updates_badge(logged_in):
    logged_in.add_to_cart(BACKPACK)
    assert logged_in.cart_count() == 1


def test_add_multiple_items(logged_in):
    logged_in.add_to_cart(BACKPACK)
    logged_in.add_to_cart(BIKE_LIGHT)
    assert logged_in.cart_count() == 2


def test_cart_page_lists_added_items(logged_in, cart_page):
    logged_in.add_to_cart(BACKPACK)
    logged_in.add_to_cart(BIKE_LIGHT)
    logged_in.open_cart()
    assert cart_page.is_loaded()
    assert sorted(cart_page.item_names()) == sorted([BACKPACK, BIKE_LIGHT])


def test_remove_item_from_cart(logged_in):
    logged_in.add_to_cart(BACKPACK)
    logged_in.remove_from_cart(BACKPACK)
    assert logged_in.cart_count() == 0
