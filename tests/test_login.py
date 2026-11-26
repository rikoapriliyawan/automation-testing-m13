import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from utils import config


def test_login_valid(driver):
    page = LoginPage(driver, config.BASE_URL, config.TIMEOUT).open()
    page.login(config.TEST_USER, config.TEST_PASS)
    WebDriverWait(driver, config.TIMEOUT).until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url


def test_login_password_salah(driver):
    page = LoginPage(driver, config.BASE_URL, config.TIMEOUT).open()
    page.login(config.TEST_USER, "password_salah")
    WebDriverWait(driver, config.TIMEOUT).until(
        EC.text_to_be_present_in_element(LoginPage.ERROR, "salah"))
    assert "login" in driver.current_url
