from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def item_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
