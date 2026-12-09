"""Fixtures compartidos y captura automática de screenshots cuando falla un test."""
import os
import re
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import get_logger

log = get_logger("conftest")
SCREENSHOT_DIR = Path(__file__).resolve().parent / "screenshots"


@pytest.fixture
def driver(request):
    """Abre un Chrome nuevo para cada test (tests independientes) y lo cierra al final."""
    options = webdriver.ChromeOptions()
    # En GitHub Actions (CI) o con HEADLESS=1 corre sin ventana
    if os.getenv("HEADLESS") == "1" or os.getenv("CI"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1366,900")
    options.add_argument("--incognito")
    # Evita el popup de "contraseña filtrada" de Chrome que tapa la página de SauceDemo
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    log.info("Abriendo Chrome para: %s", request.node.name)
    drv = webdriver.Chrome(options=options)  # Selenium Manager descarga el driver solo
    yield drv
    log.info("Cerrando Chrome")
    drv.quit()


@pytest.fixture
def inventory(driver):
    """Deja al usuario logueado en la página de productos."""
    LoginPage(driver).open().login("standard_user", "secret_sauce")
    page = InventoryPage(driver)
    assert page.is_loaded(), "No se pudo iniciar sesión"
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla: guarda un screenshot y lo adjunta al reporte HTML."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return

    drv = item.funcargs.get("driver")
    if drv is None:  # test de API, no hay navegador
        return

    SCREENSHOT_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    test_name = re.sub(r"[^\w-]", "_", item.name)
    path = SCREENSHOT_DIR / f"{test_name}_{timestamp}.png"
    drv.save_screenshot(str(path))
    log.error("Test fallido. Screenshot guardado en %s", path)

    html_plugin = item.config.pluginmanager.getplugin("html")
    if html_plugin:
        extras = getattr(report, "extras", [])
        extras.append(html_plugin.extras.image(drv.get_screenshot_as_base64(), "Screenshot"))
        report.extras = extras
