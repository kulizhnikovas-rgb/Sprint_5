from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import MainLocators

class TestConstructor:
    def test_switch_to_sauces_section(self, driver):
        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*MainLocators.TAB_SAUCES).click()

        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(MainLocators.TAB_ACTIVE, "Соусы"))

        assert "Соусы" in driver.find_element(*MainLocators.TAB_ACTIVE).text


    def test_switch_to_fillings_section(self,driver):
         driver.get("https://stellarburgers.education-services.ru/")

         driver.find_element(*MainLocators.TAB_FILLINGS).click()

         WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(MainLocators.TAB_ACTIVE, "Начинки"))

         assert "Начинки" in driver.find_element(*MainLocators.TAB_ACTIVE).text


    def test_switch_to_buns_section(self,driver):
        driver.get("https://stellarburgers.education-services.ru/")

        driver.find_element(*MainLocators.TAB_SAUCES).click()

        driver.find_element(*MainLocators.TAB_BUNS).click()

        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element(MainLocators.TAB_ACTIVE, "Булки"))

        assert "Булки" in driver.find_element(*MainLocators.TAB_ACTIVE).text