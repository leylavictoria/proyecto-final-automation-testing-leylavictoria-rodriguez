import pytest

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.reader import leer_json

DATOS = leer_json("checkout.json")
CASOS_INVALIDOS = DATOS["casos_invalidos"]


def llegar_al_formulario(driver):
    """Agrega un producto, abre el carrito y entra al checkout."""
    inventario = InventoryPage(driver)
    inventario.agregar_primer_producto()
    inventario.ir_al_carrito()
    CartPage(driver).ir_a_checkout()


def test_checkout_completo(driver_logueado):
    llegar_al_formulario(driver_logueado)
    checkout = CheckoutPage(driver_logueado)

    valido = DATOS["valido"]
    checkout.completar_datos(valido["nombre"], valido["apellido"], valido["codigo_postal"])
    checkout.continuar()
    checkout.finalizar()

    assert "Thank you for your order" in checkout.obtener_confirmacion()


@pytest.mark.parametrize(
    "caso", CASOS_INVALIDOS, ids=[c["caso"] for c in CASOS_INVALIDOS]
)
def test_checkout_datos_incompletos(driver_logueado, caso):
    llegar_al_formulario(driver_logueado)
    checkout = CheckoutPage(driver_logueado)

    checkout.completar_datos(caso["nombre"], caso["apellido"], caso["codigo_postal"])
    checkout.continuar()

    assert caso["mensaje_esperado"] in checkout.obtener_error()