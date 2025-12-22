from locators import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from test_data import *


class TestUserLogout:

    def test_logout_user_success(self, driver, user_login):
        driver.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.invisibility_of_element_located(USER_AVATAR))
        assert not driver.find_elements(*PROFILE_NAME)
        assert driver.find_element(*LOGIN_REGISTRATION_BUTTON).is_displayed()

        