from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_agregar_producto_al_carrito(driver_logueado):
    inventario = InventoryPage(driver_logueado)

    nombre = inventario.agregar_primer_producto()
    assert inventario.obtener_contador_carrito() == "1"

    inventario.ir_al_carrito()
    carrito = CartPage(driver_logueado)

    assert carrito.esta_en_carrito()
    assert nombre in carrito.obtener_nombres_items()