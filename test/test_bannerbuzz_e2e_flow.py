import pytest
import os
from pom.HomePage import HomePage
from pom.ProductPage import ProductPage
from pom.CartPage import CartPage
from utilities.logger import get_logger


@pytest.mark.usefixtures("setup")
class TestBannerBuzzFlow:
    def test_product_purchase_flow(self):
        logger = get_logger()

        home = HomePage(self.driver, logger)
        product = ProductPage(self.driver, logger)
        cart = CartPage(self.driver, logger)

        home.select_first_product()

        product.choose_product_size()
        
        product.choose_product_side()
        product.choose_product_upgrade()
        product.choose_product_hanging_option()
        product.choose_product_lamination()
        product.choose_product_wind_span()
        product.choose_product_pantone()
        product.choose_product_user_comment()
        product.click_select_design_method()
        product.choose_upload_artwork()
        file_path = os.path.abspath("sample.jpg")
        product.upload_artwork("C:/Users/Admin/PycharmProjects/CPProject/sample.jpg")
        product.click_add_to_cart()

        cart.update_quantity()
        cart.go_to_cart()
        logger.info("Test Completed Successfully")
