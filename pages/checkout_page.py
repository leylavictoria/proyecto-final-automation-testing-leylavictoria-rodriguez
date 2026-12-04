from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import TIMEOUT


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
        self.wait.until(
            EC.visibility_of_element_located(self.CAMPO_NOMBRE)
        ).send_keys(nombre)
        self.driver.find_element(*self.CAMPO_APELLIDO).send_keys(apellido)
        self.driver.find_element(*self.CAMPO_CODIGO_POSTAL).send_keys(codigo_postal)

    def continuar(self):
        self.driver.find_element(*self.BOTON_CONTINUAR).click()

    def finalizar(self):
        self.wait.until(EC.element_to_be_clickable(self.BOTON_FINALIZAR)).click()

    def obtener_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.MENSAJE_ERROR)
        ).text

    def obtener_confirmacion(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.MENSAJE_CONFIRMACION)
        ).text