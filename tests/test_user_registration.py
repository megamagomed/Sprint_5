from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from test_data import *
from test_data import Urls, TestData as TD
from helpers import EmailGenerator as EG

class TestUserRegistration:


    def test_user_registration_success(self, driver):
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(ENTER_EMAIL_INPUT))
        driver.find_element(*ENTER_EMAIL_INPUT).send_keys(EG.valid_user_email())
        driver.find_element(*ENTER_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, f"{TD.profile_name_text}"))
        assert driver.current_url ==  Urls.REGISTRATION_PAGE

    def test_user_registration_invalid_email_format_fails(self, driver):
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(ENTER_EMAIL_INPUT))
        driver.find_element(*ENTER_EMAIL_INPUT).send_keys(EG.invalid_user_email())
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(REGISTRATION_ERROR, "Ошибка"))
        assert driver.find_element(*ENTER_EMAIL_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*ENTER_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*REPEAT_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
    
    def test_user_registration_existing_user_fails(self, driver, user_registration):
        user_email = EG.valid_user_email()
        user_registration(user_email)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        driver.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_REGISTRATION_BUTTON))
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,3).until(EC.element_to_be_clickable(ENTER_EMAIL_INPUT))
        driver.find_element(*ENTER_EMAIL_INPUT).send_keys(user_email)
        driver.find_element(*ENTER_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*REPEAT_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(REGISTRATION_ERROR, "Ошибка"))
        assert driver.find_element(*ENTER_EMAIL_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*ENTER_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*REPEAT_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'     

