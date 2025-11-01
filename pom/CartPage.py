from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utilities.utils import wait


class CartPage:
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    update_button = (By.XPATH, "//button[normalize-space()='Go To Cart']")
    quantity_field = (By.XPATH, "//input[@name='quantity' or contains(@class,'qty-input')]")
    plus_btn_xpath=(By.XPATH, "//button[@class='linkButton plusBtn']")

    def update_quantity(self):
        plus_button = self.driver.find_element(*self.plus_btn_xpath)
        for i in range(4):
            plus_button.click()
            wait(1)
        wait(3)

    def go_to_cart(self):
        update_btn_element = WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.update_button)
        )
        update_btn_element.click()

