from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "span.title")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_SELECT = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def is_loaded(self):
        self.wait.until(EC.url_contains("inventory.html"))
        return self.text_of(self.TITLE) == "Products"

    def add_to_cart(self, product_id):
        """product_id es el sufijo del botón, ej: 'sauce-labs-backpack'."""
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def remove_from_cart(self, product_id):
        self.click((By.ID, f"remove-{product_id}"))

    def cart_count(self):
        # El badge no existe cuando el carrito está vacío
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def sort_by(self, value):
        """value: 'az', 'za', 'lohi' o 'hilo'."""
        self.log.info("Ordenando productos por '%s'", value)
        Select(self.find(self.SORT_SELECT)).select_by_value(value)

    def get_prices(self):
        return [float(p.text.replace("$", "")) for p in self.find_all(self.ITEM_PRICES)]

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
