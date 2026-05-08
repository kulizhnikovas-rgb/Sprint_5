from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import RegLocators


class TestRegistration:
    def test_registration_success(self, driver, new_user_data):
        driver.get("https://stellarburgers.education-services.ru/register")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegLocators.REG_NAME)).send_keys(new_user_data["name"])

        driver.find_element(*RegLocators.REG_EMAIL).send_keys(new_user_data["email"])
        driver.find_element(*RegLocators.REG_PASSWORD).send_keys(new_user_data["password"])
        driver.find_element(*RegLocators.REG_BUTTON).click()

        WebDriverWait(driver, 3).until(expected_conditions.url_contains("/login"))

        assert "/login" in driver.current_url

    def test_registration_error_short_password(self, driver, new_user_data):
        driver.get("https://stellarburgers.education-services.ru/register")

        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegLocators.REG_NAME))

        driver.find_element(*RegLocators.REG_NAME).send_keys(new_user_data["name"])
        driver.find_element(*RegLocators.REG_EMAIL).send_keys(new_user_data["email"])
        driver.find_element(*RegLocators.REG_PASSWORD).send_keys("1234")

        driver.find_element(*RegLocators.REG_BUTTON).click()

        error_element = WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegLocators.PASSWORD_EROR))
        assert error_element.text == 'Некорректный пароль'

