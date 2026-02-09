import pytest
from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager

from pages.home_page import HomePage
from utils.urls import Urls


@pytest.fixture
def driver():
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def home_page(driver):
    page = HomePage(driver)
    page.open(Urls.MAIN_PAGE)
    page.accept_cookies()
    return page
