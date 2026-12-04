from pages.login_page import LoginPage
from utils.logger import logger


def test_login_credenciales_invalidas(driver):
    """Prueba de login con credenciales incorrectas"""
    try:
        logger.info("Iniciando prueba de login con credenciales invalidas")
        login_page = LoginPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info("Pagina abierta correctamente")

        login_page.login("standard_user", "contrasena_equivocada")
        logger.info("Ingreso de credenciales realizadas")

        error = login_page.obtener_mensaje_error()
        assert "Epic sadface" in error
        logger.info("Mensaje de error validado correctamente")
    except Exception:
        logger.exception("Error durante la prueba de login con credenciales invalidas")
        raise
