from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def is_opened(self):
        return self.driver.current_url == 'https://www.saucedemo.com/cart.html'

    def go_to_checkout(self):
        self.wait.until(EC.presence_of_element_located((By.ID, 'checkout'))).click()
