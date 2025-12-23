from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import *
from test_data import TestData as TD, Urls


class TestCreateAd:

    def test_create_ad_unauthorised_user_failed(self, driver):
        driver.find_element(*CREATE_AD_BUTTON).click()
        assert driver.find_element(*AUTHORISED_POPUP).text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorised_user_success(self, driver, user_login):
        WebDriverWait(driver,5).until(EC.text_to_be_present_in_element(PROFILE_NAME, TD.profile_name_text))
        driver.find_element(*CREATE_AD_BUTTON).click()
        driver.find_element(*PRODUCT_NAME_INPUT).send_keys(TD.product_name)
        driver.find_element(*CATEGORY_DROPDOWN).click()
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CATEGORY_DROPDOWN_SELECT_CATEGORY(TD.category)))
        driver.find_element(*CATEGORY_DROPDOWN_SELECT_CATEGORY(TD.category)).click()
        driver.find_element(*CITY_DROPDOWN).click()
        WebDriverWait(driver, 5).until(EC.element_to_be_clickable(CITY_DROPDOWN_SELECT_CITY(TD.city)))
        driver.find_element(*CITY_DROPDOWN_SELECT_CITY(TD.city)).click()
        driver.find_element(*PRODUCT_CONDITION(TD.condition)).click()
        driver.find_element(*PUBLIC_AD_BUTTON).click()
        driver.get(Urls.PROFILE_PAGE)

        WebDriverWait(driver,5).until(EC.visibility_of_element_located(AD_CARD))
        assert driver.find_element(*AD_CARD_PRODUCT_NAME).text == TD.product_name
        assert driver.find_element(*AD_CARD_CITY).text == TD.city

