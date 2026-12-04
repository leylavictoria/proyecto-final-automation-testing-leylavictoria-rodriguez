from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import TIMEOUT


class InventoryPage:
    """Página de catálogo de productos."""

    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    MENU_HAMBURGUESA = (By.ID, "react-burger-menu-btn")
    FILTRO_ORDEN = (By.CLASS_NAME, "product_sort_container")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def obtener_titulo(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.TITULO)
        ).text

    def obtener_productos(self):
        return self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCTOS)
        )

    def menu_visible(self):
        return self.wait.until(
            EC.presence_of_element_located(self.MENU_HAMBURGUESA)
        ).is_displayed()

    def filtro_visible(self):
        return self.driver.find_element(*self.FILTRO_ORDEN).is_displayed()

    def obtener_datos_primer_producto(self):
        """Devuelve (nombre, precio) del primer producto."""
        primero = self.obtener_productos()[0]
        nombre = primero.find_element(*self.NOMBRE_PRODUCTO).text
        precio = primero.find_element(*self.PRECIO_PRODUCTO).text
        return nombre, precio

    def agregar_primer_producto(self):
        """Agrega el primer producto al carrito y devuelve su nombre."""
        primero = self.obtener_productos()[0]
        nombre = primero.find_element(*self.NOMBRE_PRODUCTO).text
        primero.find_element(By.TAG_NAME, "button").click()
        return nombre

    def obtener_contador_carrito(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CONTADOR_CARRITO)
        ).text

    def ir_al_carrito(self):
        self.driver.find_element(*self.ICONO_CARRITO).click()