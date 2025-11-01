from selenium.webdriver.common.by import By
from pom.CartPage import CartPage
from utilities.utils import wait,take_screenshot,safe_click



class ProductPage:
    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger
        self.scroll_click = safe_click
        self.error_pic= take_screenshot

    Orientation_xpath = (By.XPATH, "//div[@class='orientationSection']/span[2]")
    Size_xpath = (By.XPATH, "(//span[normalize-space()='4 x 2'])[1]")
    Side_xpath = (By.XPATH, "(//span[normalize-space()='Double Sided'])[1]")
    Upgrade_premium_xpath = (By.XPATH, "(//span[normalize-space()='Heavy Duty 16 Oz (UV Print)'])[1]")
    Hanging_option_xpath = (By.XPATH, "//span[normalize-space()='Ultra-strong Adhesive Tabs']")
    Lamination_xpath = (By.XPATH, "(//span[contains(text(),'No')])[2]")
    wind_span_xpath = (By.XPATH, "//span[normalize-space()='Yes']")
    pantone_xpath = (By.XPATH, "//input[@id='pms']")
    user_comment_xpath = (By.XPATH, "//textarea[@id='user_comment']")
    cart_pls_btn_xpath = (By.XPATH, "//button[@aria-label='plusbtn']")
    select_design_method_btn = (By.XPATH, "//button[contains(text(),'Select Design Method')]")
    upload_artwork_option = (By.XPATH, "//div[@class='haveAnArtwork']")
    file_upload_input = (By.XPATH, "//input[@type='file']")
    add_to_cart_btn = (By.XPATH, "//button[contains(text(),'Add to Cart')]")



    def choose_product_orientation(self):
        self.scroll_click(self.driver, self.Orientation_xpath, "Orientation option", self.logger)

    def choose_product_size(self):
        self.scroll_click(self.driver,self.Size_xpath, "Product Size",self.logger)

    def choose_product_side(self):
        self.scroll_click(self.driver,self.Side_xpath, "Product Side", self.logger)

    def choose_product_upgrade(self):
        self.scroll_click(self.driver,self.Upgrade_premium_xpath, "Upgrade Premium",self.logger)

    def choose_product_hanging_option(self):
        self.scroll_click(self.driver,self.Hanging_option_xpath, "Hanging Option",self.logger)

    def choose_product_lamination(self):
        self.scroll_click(self.driver,self.Lamination_xpath, "Lamination Option",self.logger)

    def choose_product_wind_span(self):
        self.scroll_click(self.driver,self.wind_span_xpath, "Wind Span Option",self.logger)

    def choose_product_pantone(self):
        self.logger.info("Entered Pantone color comment successfully.")
        self.driver.find_element(*self.pantone_xpath).send_keys("Pantone color comment in text field success")

    def choose_product_user_comment(self):
        self.logger.info("Entered User comment successfully.")
        self.driver.find_element(*self.user_comment_xpath).send_keys("User comment in text field success")

    def click_select_design_method(self):
        self.scroll_click(self.driver,self.select_design_method_btn, "Select Design Method Button",self.logger)

    def choose_upload_artwork(self):
        self.scroll_click(self.driver,self.upload_artwork_option, "Upload Artwork Option",self.logger)

    def upload_artwork(self, file_path):
        try:
            element = self.driver.find_element(*self.file_upload_input)
            element.send_keys(file_path)

            wait(5)
        except Exception as e:
            self.logger.error(f"Failed to upload artwork: {e}")
            self.take_screenshot("upload_artwork_error.png")

    def click_add_to_cart(self):
        self.scroll_click(self.driver,self.add_to_cart_btn, "Add to Cart Button",self.logger)
        wait(5)

