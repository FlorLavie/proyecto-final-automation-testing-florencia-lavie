"""Flujo completo de compra con datos leídos de data/checkout_data.csv."""
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_loader import load_csv

pytestmark = pytest.mark.ui

CHECKOUT_DATA = load_csv("checkout_data.csv")


def go_to_checkout(inventory):
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.go_to_cart()
    CartPage(inventory.driver).checkout()
    return CheckoutPage(inventory.driver)


@pytest.mark.parametrize("customer", CHECKOUT_DATA,
                         ids=[f"{c['first_name']}_{c['last_name']}" for c in CHECKOUT_DATA])
def test_checkout_complete(inventory, customer):
    checkout = go_to_checkout(inventory)
    checkout.fill_info(customer["first_name"], customer["last_name"], customer["postal_code"])
    checkout.finish()
    assert checkout.complete_message() == "Thank you for your order!"


def test_checkout_without_postal_code_shows_error(inventory):
    checkout = go_to_checkout(inventory)
    checkout.fill_info("Ana", "Gomez", "")
    assert "Postal Code is required" in checkout.get_error()
