"""Login con datos leídos de data/login_data.json (incluye escenarios negativos)."""
import pytest
from selenium.webdriver.support import expected_conditions as EC

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_json

pytestmark = pytest.mark.ui

LOGIN_CASES = load_json("login_data.json")


@pytest.mark.parametrize("data", LOGIN_CASES, ids=[c["case"] for c in LOGIN_CASES])
def test_login(driver, data):
    login_page = LoginPage(driver).open()
    login_page.login(data["username"], data["password"])

    if data["should_login"]:
        assert InventoryPage(driver).is_loaded()
    else:
        assert data["error"] in login_page.get_error()
        assert "inventory" not in driver.current_url


def test_logout(inventory):
    inventory.logout()
    login_page = LoginPage(inventory.driver)
    login_page.wait.until(EC.visibility_of_element_located(LoginPage.LOGIN_BUTTON))
    assert inventory.driver.current_url.rstrip("/").endswith("saucedemo.com")
