"""Clase base del Page Object Model: acciones comunes con esperas explícitas."""
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.logger import get_logger

BASE_URL = "https://www.saucedemo.com/"


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.log = get_logger(self.__class__.__name__)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.log.info("Click en %s", locator[1])
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        self.log.info("Escribiendo en %s", locator[1])
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text
