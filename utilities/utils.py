import time
from selenium.common.exceptions import TimeoutException, NoSuchElementException, ElementClickInterceptedException
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def wait(seconds=2):
    time.sleep(seconds)


def safe_click(driver, locator, element_name="AssignmentOne", logger=None):
    try:
        element = WebDriverWait(driver, 15).until(EC.element_to_be_clickable(locator))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        ActionChains(driver).move_to_element(element).click().perform()
        if logger:
            logger.info(f"Clicked on {element_name}")
    except (TimeoutException, NoSuchElementException):
        if logger:
            logger.error(f"{element_name} not found or not clickable.")
        raise
    except ElementClickInterceptedException:
        if logger:
            logger.warning(f"Click intercepted for {element_name}. Retrying...")
        driver.execute_script("arguments[0].click();", element)
    except Exception as e:
        if logger:
            logger.error(f"Unexpected error while clicking {element_name}: {e}")
        raise


def take_screenshot(self, filename):
    path = f"C:/Users/Admin/PycharmProjects/CPProject/screenshots/{filename}"
    self.driver.save_screenshot(path)
    self.logger.info(f"Screenshot saved: {path}")
