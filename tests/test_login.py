import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import LoginLocators, MainLocators, HeaderLocators, RegLocators, ForgotPassLocators

class TestLogin:

    @pytest.mark.parametrize("url, button_locator", [
        ("https://stellarburgers.education-services.ru/", MainLocators.GO_TO_LOGIN),
        ("https://stellarburgers.education-services.ru/", HeaderLocators.ACCOUNT_BUTTON),
        ("https://stellarburgers.education-services.ru/register", RegLocators.LOGIN_LINK),
        ("https://stellarburgers.education-services.ru/forgot-password", ForgotPassLocators.RETURN_TO_LOGIN_LINK)
    ])

    def test_login_from_different_points(self, driver, registered_user, url, button_locator):
        
        driver.get(url)

        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(button_locator)).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(LoginLocators.EMAIL_INPUT))

        driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(registered_user["email"])
        driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(registered_user["password"])
        driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
        
        WebDriverWait(driver, 3).until(expected_conditions.url_to_be("https://stellarburgers.education-services.ru/"))

        assert driver.current_url == "https://stellarburgers.education-services.ru/"