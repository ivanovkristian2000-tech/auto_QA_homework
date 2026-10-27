from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_iframe(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/iframes.html")
    iframe = driver.find_element(By.ID, 'my-iframe')
    driver.switch_to.frame(iframe)
    wait = WebDriverWait(driver, 10)
    paragraphs = wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, "p")))

    found = False
    for p in paragraphs:
        if 'semper posuere integer et senectus justo curabitur.' in p.text:
            found = True
            assert p.is_displayed()
            break
    assert found

