from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()



def test_get_screenshot(driver):
    driver.get("https://itcareerhub.de/ru")
    driver.fullscreen_window()
    pay_method = driver.find_element(By.LINK_TEXT, 'Способы оплаты')
    pay_method.click()
    time.sleep(3)
    driver.save_screenshot('pay_method.png')





