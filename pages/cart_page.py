from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import TIMEOUT
from utils.logger import get_logger

log = get_logger("cart_page")


class CartPage:
    """Página del carrito de compras."""

    NOMBRES_ITEMS = (By.CLASS_NAME, "inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def esta_en_carrito(self):
        self.wait.until(EC.url_contains("/cart.html"))
        log.info("Página del carrito cargada")
        return "/cart.html" in self.driver.current_url

    def obtener_nombres_items(self):
        items = self.wait.until(
            EC.visibility_of_all_elements_located(self.NOMBRES_ITEMS)
        )
        nombres = [item.text for item in items]
        log.info(f"Productos en el carrito: {nombres}")
        return nombres

    def ir_a_checkout(self):
        log.info("Click en Checkout")
        self.wait.until(EC.element_to_be_clickable(self.BOTON_CHECKOUT)).click()