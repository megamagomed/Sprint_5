from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from test_data import *
from test_data import Urls, TestData as TD
from helpers import EmailGenerator as EG

class TestUserLogin:

    def test_login_user_success(self, driver, user_registration):
        user_email = EG.valid_user_email()
        user_registration(user_email)
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, TD.profile_name_text))
        driver.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_REGISTRATION_BUTTON))
        driver.find_element(*LOGIN_REGISTRATION_BUTTON).click()
        driver.find_element(*ENTER_EMAIL_INPUT).send_keys(user_email)
        driver.find_element(*ENTER_PASSWORD_INPUT).send_keys(TD.password)
        driver.find_element(*LOGIN_BUTTON).click()
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, TD.profile_name_text))
        assert driver.current_url == Urls.LOGIN_PAGE
        assert driver.find_element(*PROFILE_NAME).text == TD.profile_name_text
        assert driver.find_element(*USER_AVATAR).is_displayed()

        
    
        