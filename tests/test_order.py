import pytest
import allure

from pages.order_page import OrderPage
from utils.test_data import ORDER_DATA
from locators.locators import YaScooterHomePageLocator


@allure.feature("Заказ самоката")
class TestOrder:

    @pytest.mark.parametrize("button", [
        YaScooterHomePageLocator.TOP_ORDER_BUTTON,
        YaScooterHomePageLocator.BOTTOM_ORDER_BUTTON
    ])
    @pytest.mark.parametrize("data", ORDER_DATA)
    def test_order_flow(self, driver, home_page, button, data):
        home_page.click_order_button(button)

        order_page = OrderPage(driver)
        order_page.fill_first_form(data)
        order_page.fill_second_form(data)

        assert order_page.is_order_created()
