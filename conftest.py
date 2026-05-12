import pytest
from selenium import webdriver
import random
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import RegLocators

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()

@pytest.fixture
def new_user_data():
    name = "sofia"
    last_name = "kotsar"
    cogort = "46"
    numbers = random.randint(100, 999)

    email = f"pass{name}{last_name}{cogort}{numbers}@yandex.ru"
    password = f"pass{random.randint(100000, 999999)}"

    return { "name" : name,
             "email" : email,
             "password": password}

@pytest.fixture
def registered_user(driver, new_user_data):
    driver.get("https://stellarburgers.education-services.ru/register")

    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(RegLocators.REG_NAME)).send_keys(new_user_data["name"])

    driver.find_element(*RegLocators.REG_EMAIL).send_keys(new_user_data["email"])
    driver.find_element(*RegLocators.REG_PASSWORD).send_keys(new_user_data["password"])

    driver.find_element(*RegLocators.REG_BUTTON).click()

    WebDriverWait(driver, 3).until(expected_conditions.url_contains("/login"))

    return new_user_data