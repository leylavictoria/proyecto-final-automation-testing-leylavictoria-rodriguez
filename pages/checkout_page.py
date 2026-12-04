from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import TIMEOUT
from utils.logger import get_logger

log = get_logger("checkout_page")


class CheckoutPage:
    """Páginas del proceso de compra (datos, resumen y confirmación)."""

    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    MENSAJE_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def completar_datos(self, nombre, apellido, codigo_postal):
        log.info(
            f"Completando datos: nombre='{nombre}', apellido='{apellido}', "
            f"código postal='{codigo_postal}'"
        )
        self.wait.until(
            EC.visibility_of_element_located(self.CAMPO_NOMBRE)
        ).send_keys(nombre)
        self.wait.until(
            EC.visibility_of_element_located(self.CAMPO_APELLIDO)
        ).send_keys(apellido)
        self.wait.until(
            EC.visibility_of_element_located(self.CAMPO_CODIGO_POSTAL)
        ).send_keys(codigo_postal)

    def continuar(self):
        log.info("Click en Continue")
        self.wait.until(EC.element_to_be_clickable(self.BOTON_CONTINUAR)).click()

    def finalizar(self):
        log.info("Click en Finish")
        self.wait.until(EC.element_to_be_clickable(self.BOTON_FINALIZAR)).click()

    def obtener_error(self):
        texto = self.wait.until(
            EC.visibility_of_element_located(self.MENSAJE_ERROR)
        ).text
        log.info(f"Mensaje de error mostrado: '{texto}'")
        return texto

    def obtener_confirmacion(self):
        texto = self.wait.until(
            EC.visibility_of_element_located(self.MENSAJE_CONFIRMACION)
        ).text
        log.info(f"Mensaje de confirmación: '{texto}'")
        return texto