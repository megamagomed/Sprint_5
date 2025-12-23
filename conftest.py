import pytest
from selenium import webdriver
from locators import *
from test_data import *
from test_data import Urls, TestData as TD
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from helpers import EmailGenerator as EG


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(Urls.MAIN_PAGE)
    yield driver
    driver.quit()

@pytest.fixture   
def user_registration(driver):
    def registration(email):
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(ENTER_EMAIL_INPUT))
        driver.find_element(*ENTER_EMAIL_INPUT).send_keys(email)
        driver.find_element(*ENTER_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
    return registration

@pytest.fixture
def user_login(driver, user_registration):
    registration = user_registration
    user_email = EG.valid_user_email()
    registration(user_email)
    WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, TD.profile_name_text))
    driver.find_element(*LOGOUT_BUTTON).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_REGISTRATION_BUTTON))
    driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
    driver.find_element(*ENTER_EMAIL_INPUT).send_keys(user_email)
    driver.find_element(*ENTER_PASSWORD_INPUT).send_keys(TD.password)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, TD.profile_name_text))



