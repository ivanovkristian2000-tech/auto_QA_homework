from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pytest



@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get('https://itcareerhub.de/ru')
    yield driver
    driver.quit()



def test_site_career_hub(driver):

    wait = WebDriverWait(driver, 60)

    logo = driver.find_element(By.CSS_SELECTOR, '.tn-atom__img.t-img.loaded')
    button_program = driver.find_element(By.XPATH, '//span[text()="Программы"]')
    payment_method_button = driver.find_element(By.XPATH, '//span[text()="Способы оплаты"]')
    about_us_button = driver.find_element(By.XPATH, '//span[text()="О нас"]')
    reviews_button = driver.find_element(By.XPATH, '//span[text()="Отзывы"]')
    blog_button = driver.find_element(By.XPATH, '//span[text()="Блог"]')
    ru_button = driver.find_element(By.XPATH, '//span[text()="ru"]')
    de_button = driver.find_element(By.XPATH, '//a[text()="de"]')

    assert logo.is_displayed()
    assert button_program.is_displayed()
    assert payment_method_button.is_displayed()
    assert about_us_button.is_displayed()
    assert reviews_button.is_displayed()
    assert blog_button.is_displayed()
    assert ru_button.is_displayed()
    assert de_button.is_displayed()

    contacts = driver.find_element(By.XPATH,'//h1[contains(., "Контакты")]')

    assert contacts.is_displayed()

    contacts.click()
    call_back_button = wait.until(EC.element_to_be_clickable((By.XPATH, '//span[text()="ОБРАТНЫЙ ЗВОНОК"]')))

    call_back_button.click()
    text_consultation = wait.until(EC.visibility_of_element_located((By.XPATH,'//span[text()="бесплатную"]/parent::div')))

    assert ("Запишитесь на бесплатную карьерную консультацию" in text_consultation.text)
