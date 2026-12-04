from pages.inventory_page import InventoryPage


def test_catalogo_productos(driver_logueado):
    inventario = InventoryPage(driver_logueado)

    assert inventario.obtener_titulo() == "Products"
    assert len(inventario.obtener_productos()) > 0
    assert inventario.menu_visible(), "El menú hamburguesa no está visible"
    assert inventario.filtro_visible(), "El filtro de orden no está visible"

    nombre, precio = inventario.obtener_datos_primer_producto()
    assert nombre != "", "El primer producto no tiene nombre"
    assert precio.startswith("$"), f"Formato de precio inesperado: '{precio}'"