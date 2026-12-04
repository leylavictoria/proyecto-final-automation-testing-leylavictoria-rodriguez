import base64
import datetime
import os
import re

import pytest
from pytest_html import extras
from selenium import webdriver

from pages.login_page import LoginPage
from utils.helpers import USUARIO_VALIDO, PASSWORD_VALIDO


@pytest.fixture
def driver():
    """Abre un navegador nuevo por test y lo cierra al terminar."""
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def driver_logueado(driver):
    """Navegador ya logueado con el usuario válido."""
    login = LoginPage(driver)
    login.abrir()
    login.login(USUARIO_VALIDO, PASSWORD_VALIDO)
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla, guarda la captura y la adjunta al reporte HTML."""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is None:
            return  # test sin navegador (por ejemplo, de API)

        nombre = re.sub(r"[^\w\-]", "_", item.name)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        carpeta = os.path.join("reports", "screenshots")
        os.makedirs(carpeta, exist_ok=True)

        driver.save_screenshot(os.path.join(carpeta, f"{nombre}_{timestamp}.png"))

        adjuntos = getattr(report, "extras", [])
        adjuntos.append(extras.png(driver.get_screenshot_as_base64()))
        report.extras = adjuntos