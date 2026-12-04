import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.helpers import USUARIO_VALIDO, PASSWORD_VALIDO
from utils.reader import leer_csv

CASOS_NEGATIVOS = leer_csv("login_negativo.csv")


def test_login_exitoso(driver):
    login = LoginPage(driver)
    login.abrir()
    login.login(USUARIO_VALIDO, PASSWORD_VALIDO)

    assert "/inventory.html" in driver.current_url
    assert InventoryPage(driver).obtener_titulo() == "Products"


@pytest.mark.parametrize(
    "caso", CASOS_NEGATIVOS, ids=[c["caso"] for c in CASOS_NEGATIVOS]
)
def test_login_negativo(driver, caso):
    login = LoginPage(driver)
    login.abrir()
    login.login(caso["usuario"], caso["password"])

    assert caso["mensaje_esperado"] in login.obtener_error()
    assert "/inventory.html" not in driver.current_url