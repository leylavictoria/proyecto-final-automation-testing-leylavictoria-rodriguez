from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import BASE_URL, TIMEOUT


class LoginPage:
    """Página de login de SauceDemo."""

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def abrir(self):
        self.driver.get(BASE_URL)

    def ingresar_usuario(self, usuario):
        self.wait.until(
            EC.visibility_of_element_located(self.CAMPO_USUARIO)
        ).send_keys(usuario)

    def ingresar_password(self, password):
        self.driver.find_element(*self.CAMPO_PASSWORD).send_keys(password)

    def hacer_click_login(self):
        self.driver.find_element(*self.BOTON_LOGIN).click()

    def login(self, usuario, password):
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()

    def obtener_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.MENSAJE_ERROR)
        ).text