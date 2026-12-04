import pytest
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import logger


def test_producto_sin_stock(driver):
    """Prueba que falla al intentar agregar un producto que no existe"""
    try:
        logger.info("Iniciando prueba de producto sin stock")
        inventory_page = InventoryPage(driver)

        driver.get("https://www.saucedemo.com/")
        logger.info("Pagina abierta correctamente")

        login_page = LoginPage(driver)
        login_page.login("standard_user", "secret_sauce")
        logger.info("Sesion iniciada correctamente")

        # Intentar agregar un producto que no existe en el inventario
        # Debe lanzar AssertionError porque el producto no existe
        with pytest.raises(AssertionError):
            inventory_page.agregar_producto("ProductoInexistente")

        logger.info("Producto sin stock o inexistente correctamente detectado")
    except Exception:
        logger.exception("Error durante la prueba de producto sin stock")
        raise
