from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_first_name_input(self):
        return self.wait.until(EC.element_to_be_clickable((By.ID, 'first-name')))

    def get_last_name_input(self):
        return self.wait.until(EC.element_to_be_clickable((By.ID, 'last-name')))

    def get_postal_code_input(self):
        return self.wait.until(EC.element_to_be_clickable((By.ID, 'postal-code')))

    def enter_first_name_input(self, first_name):
        frist_name_filed = self.get_first_name_input()
        frist_name_filed.clear()
        frist_name_filed.send_keys(first_name)

    def enter_last_name_input(self, last_name):
        last_name_filed = self.get_last_name_input()
        last_name_filed.clear()
        last_name_filed.send_keys(last_name)

    def enter_postal_code_input(self, postal_code):
        postal_code_filed = self.get_postal_code_input()
        postal_code_filed.clear()
        postal_code_filed.send_keys(postal_code)

    def click_continue_button(self):
        return self.wait.until(EC.element_to_be_clickable((By.ID, 'continue'))).click()

    def get_total(self):
        return self.wait.until(EC.presence_of_element_located(
            (By.CLASS_NAME, 'summary_total_label'))).text.replace("Total: ", "")




















