import datetime
import os
import re

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage
from utils.helpers import USUARIO_VALIDO, PASSWORD_VALIDO
from utils.logger import get_logger

log = get_logger("conftest")

@pytest.fixture
def driver():
    """Abre un navegador nuevo por test y lo cierra al terminar."""
    opciones = Options()
    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    en_ci = os.environ.get("CI") == "true"
    if en_ci:
        # En GitHub Actions no hay pantalla: Chrome corre sin ventana
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
        opciones.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=opciones)
    if not en_ci:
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
        mensaje = getattr(getattr(report.longrepr, "reprcrash", None), "message", "")
        log.error(f"FALLO: {item.nodeid} - {mensaje}")
        
        if driver is None:
            return  # test sin navegador (API)

        nombre = re.sub(r"[^\w\-]", "_", item.name)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        carpeta = os.path.join("reports", "screenshots")
        os.makedirs(carpeta, exist_ok=True)

        driver.save_screenshot(os.path.join(carpeta, f"{nombre}_{timestamp}.png"))

        adjuntos = getattr(report, "extras", [])
        adjuntos.append(extras.png(driver.get_screenshot_as_base64()))
        report.extras = adjuntos


@pytest.fixture(autouse=True)
def registrar_test(request):
    log.info(f"INICIO: {request.node.nodeid}")
    yield
    log.info(f"FIN: {request.node.nodeid}")