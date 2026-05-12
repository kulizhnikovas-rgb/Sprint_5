import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import HeaderLocators, LoginLocators, ProfileLocators

class TestProfile:
    def test_go_to_profile_cabinet(self, driver, registered_user):
        driver.get("https://stellarburgers.education-services.ru/login")

        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user['password'])
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(HeaderLocators.ACCOUNT_BUTTON)).click()
        WebDriverWait(driver, 3).until(expected_conditions.url_contains("/account/profile"))

        assert "/account/profile" in driver.current_url


    def test_switch_from_profile_to_constructor_by_button(self, driver, registered_user):
        driver.get("https://stellarburgers.education-services.ru/login")

        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user['password'])
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(HeaderLocators.ACCOUNT_BUTTON)).click()

        driver.find_element(*HeaderLocators.CONSTRUCTOR_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))

        assert driver.current_url == "https://stellarburgers.education-services.ru/"


    def test_switch_from_profile_to_constructor_by_logo(self, driver, registered_user):
        driver.get("https://stellarburgers.education-services.ru/login")

        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user['password'])
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(HeaderLocators.ACCOUNT_BUTTON)).click()

        driver.find_element(*HeaderLocators.LOGO).click()

        WebDriverWait(driver, 3).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))

        assert driver.current_url == "https://stellarburgers.education-services.ru/"


    def test_logout_from_profile(self, driver, registered_user):
        driver.get("https://stellarburgers.education-services.ru/login")

        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user['password'])
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(HeaderLocators.ACCOUNT_BUTTON)).click()
        
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(ProfileLocators.EXIT_BUTTON)).click()

        WebDriverWait(driver, 3).until(expected_conditions.url_contains("/login"))

        assert "/login" in driver.current_url
