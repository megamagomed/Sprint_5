from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from test_data import *

class TestUserLogin:

    def test_login_user_success(self, driver, user_login):
        assert driver.current_url == 'https://qa-desk.stand.praktikum-services.ru/login'
        assert driver.find_element(*PROFILE_NAME).text == profile_name_text
        assert driver.find_element(*USER_AVATAR).is_displayed()

        
    
        