from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import pytest


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


def test_drag_and_drop(driver):
    driver.get("https://www.globalsqa.com/demo-site/draganddrop/")
    wait = WebDriverWait(driver, 10)

    iframe = wait.until(EC.presence_of_element_located((By.XPATH, '//iframe[contains(@src, "/photo-manager.html")]')))
    driver.switch_to.frame(iframe)

    photos = driver.find_elements(By.CSS_SELECTOR, '#gallery li')
    trash = driver.find_element(By.ID, 'trash')

    ActionChains(driver).click_and_hold(photos[0]).move_to_element(trash).pause(1).release().perform()

    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '#trash li')))

    trash_photos = driver.find_elements(By.CSS_SELECTOR, '#trash li')
    gallery_photos = driver.find_elements(By.CSS_SELECTOR, '#gallery li')

    assert len(trash_photos) == 1
    assert len(gallery_photos) == 3





















