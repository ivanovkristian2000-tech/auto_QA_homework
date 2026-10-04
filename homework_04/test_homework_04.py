import time
from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


# def test_homework_04_button(driver):
#     driver.get("http://uitestingplayground.com/textinput")
#
#     input_element = driver.find_element(By.CLASS_NAME, 'form-control')
#     input_element.clear()
#     input_element.send_keys("ITCH")
#
#     enter_element = driver.find_element(By.ID, 'updatingButton')
#     enter_element.click()
#
#     assert 'ITCH' in enter_element.text


def test_homework_04_images(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/loading-images.html")

    wait = WebDriverWait(driver, 10)

    text_done = wait.until(EC.text_to_be_present_in_element((By.ID, 'text'), 'Done!'))
    image = driver.find_element(By.ID, 'award')
    res = image.get_attribute('alt')

    assert res == "award"






