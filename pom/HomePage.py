from selenium.webdriver.common.by import By
from utilities.utils import wait


class HomePage:
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    pop_cls_btn = (By.XPATH, "//button[@class='geoSiteBtn']")
    link_prodcut = (By.XPATH,
                    "//a[@aria-label='Custom Vinyl Banners']//p[@class='customizationButton '][normalize-space()='Customize']")

    def select_first_product(self):
        self.logger.info("Selecting first product from homepage.")
        self.driver.find_element(*self.pop_cls_btn).click()
        self.driver.find_element(*self.link_prodcut).click()
        wait(3)
