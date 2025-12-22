from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from test_data import *

class TestUserRegistration:

    
    def test_user_registration_success(self, driver, user_registration):
        user_registration(valid_user_email())

        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, f"{profile_name_text}"))
        assert driver.current_url == 'https://qa-desk.stand.praktikum-services.ru/regiatration'

    def test_user_registration_invalid_email_format_fails(self, driver, user_registration):
        
        user_registration(invalid_user_email)

        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(REGISTRATION_ERROR, "Ошибка"))
        assert driver.find_element(*ENTER_EMAIL_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*ENTER_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*REPEAT_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
    
    def test_user_registration_existing_user_fails(self, driver, user_registration):
        user_email = valid_user_email()
        user_registration(user_email)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGOUT_BUTTON))
        driver.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_REGISTRATION_BUTTON))
        user_registration(user_email)

        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(REGISTRATION_ERROR, "Ошибка"))
        assert driver.find_element(*ENTER_EMAIL_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*ENTER_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'
        assert driver.find_element(*REPEAT_PASSWORD_INPUT_BORDER).value_of_css_property('border-color') == 'rgb(255, 105, 114)'     

