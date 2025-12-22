from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (CREATE_AD_BUTTON, AUTHORISED_POPUP, PRODUCT_NAME_INPUT, 
                      CATEGORY_DROPDOWN, CATEGORY_DROPDOWN_SELECT_CATEGORY, 
                      CITY_DROPDOWN, CITY_DROPDOWN_SELECT_CITY, PRODUCT_CONDITION, PUBLIC_AD_BUTTON,
                      USER_AVATAR, AD_CARD, AD_CARD_PRODUCT_NAME, AD_CARD_CITY, FILTER_SUBMIT_BUTTON, PROFILE_NAME)
from test_data import product_name, category, city, condition, profile_name_text

class TestCreateAd:

    def test_create_ad_unauthorised_user_failed(self, driver):
        driver.find_element(*CREATE_AD_BUTTON).click()
        assert driver.find_element(*AUTHORISED_POPUP).text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorised_user_success(self, driver, user_login):
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, profile_name_text))
        driver.find_element(*CREATE_AD_BUTTON).click()
        driver.find_element(*PRODUCT_NAME_INPUT).send_keys(product_name)
        driver.find_element(*CATEGORY_DROPDOWN).click()
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CATEGORY_DROPDOWN_SELECT_CATEGORY(category)))
        driver.find_element(*CATEGORY_DROPDOWN_SELECT_CATEGORY(category)).click()
        driver.find_element(*CITY_DROPDOWN).click()
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CITY_DROPDOWN_SELECT_CITY(city)))
        driver.find_element(*CITY_DROPDOWN_SELECT_CITY(city)).click()
        driver.find_element(*PRODUCT_CONDITION(condition)).click()
        driver.find_element(*PUBLIC_AD_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(FILTER_SUBMIT_BUTTON))
        driver.find_element(*USER_AVATAR).click()

        WebDriverWait(driver,5).until(EC.visibility_of_element_located(AD_CARD))
        assert driver.find_element(*AD_CARD_PRODUCT_NAME).text == product_name
        assert driver.find_element(*AD_CARD_CITY).text == city

