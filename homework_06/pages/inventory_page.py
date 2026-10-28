from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def is_opened(self):
        return self.driver.current_url == 'https://www.saucedemo.com/inventory.html'

    PRODUCT_BUTTONS = {
        "Sauce Labs Backpack": (By.ID, "add-to-cart-sauce-labs-backpack"),
        "Sauce Labs Bolt T-Shirt": (By.ID, "add-to-cart-sauce-labs-bolt-t-shirt"),
        "Sauce Labs Onesie": (By.ID, "add-to-cart-sauce-labs-onesie"),
    }

    def add_product_to_cart(self, product_name):
        locator = self.PRODUCT_BUTTONS[product_name]
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, 'shopping_cart_link'))).click()














