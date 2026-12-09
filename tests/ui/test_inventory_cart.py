"""Navegación del catálogo y manejo del carrito."""
import pytest

from pages.cart_page import CartPage

pytestmark = pytest.mark.ui


def test_sort_by_price_low_to_high(inventory):
    inventory.sort_by("lohi")
    prices = inventory.get_prices()
    assert prices == sorted(prices)


def test_add_product_to_cart(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    assert inventory.cart_count() == 1

    inventory.go_to_cart()
    assert CartPage(inventory.driver).item_names() == ["Sauce Labs Backpack"]


def test_remove_product_from_cart(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.add_to_cart("sauce-labs-bike-light")
    assert inventory.cart_count() == 2

    inventory.remove_from_cart("sauce-labs-backpack")
    assert inventory.cart_count() == 1

    inventory.go_to_cart()
    assert CartPage(inventory.driver).item_names() == ["Sauce Labs Bike Light"]
