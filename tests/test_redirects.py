import allure
from utils.urls import Urls
from locators.locators import BasePageLocator


@allure.feature("Редиректы")
def test_yandex_logo_redirect(driver, home_page):
    home_page.click(BasePageLocator.YANDEX_SITE_BUTTON)

    driver.switch_to.window(driver.window_handles[-1])
    assert Urls.DZEN_HOME_PAGE in driver.current_url
