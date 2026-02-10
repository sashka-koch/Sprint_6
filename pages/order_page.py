import allure
from pages.base_page import BasePage
from locators.locators import YaScooterOrderPageLocator


class OrderPage(BasePage):

    @allure.step("Заполнить первую форму заказа")
    def fill_first_form(self, data):
        self.send_keys(YaScooterOrderPageLocator.FIRST_NAME_INPUT, data["first_name"])
        self.send_keys(YaScooterOrderPageLocator.LAST_NAME_INPUT, data["last_name"])
        self.send_keys(YaScooterOrderPageLocator.ADDRESS_INPUT, data["address"])
        self.click(YaScooterOrderPageLocator.SUBWAY_FIELD)
        self.click(YaScooterOrderPageLocator.SUBWAY_HINT_BUTTON(data["subway"]))
        self.send_keys(YaScooterOrderPageLocator.TELEPHONE_NUMBER_FIELD, data["phone"])
        self.click(YaScooterOrderPageLocator.NEXT_BUTTON)

    @allure.step("Заполнить вторую форму заказа")
    def fill_second_form(self, data):
        self.send_keys(YaScooterOrderPageLocator.DATE_FIELD, data["date"])
        self.click(YaScooterOrderPageLocator.RENTAL_PERIOD_FIELD)
        self.find_all(YaScooterOrderPageLocator.RENTAL_PERIOD_LIST)[0].click()
        self.find_all(YaScooterOrderPageLocator.COLOR_CHECKBOXES)[0].click()
        self.send_keys(YaScooterOrderPageLocator.COMMENT_FOR_COURIER_FIELD, data["comment"])
        self.click(YaScooterOrderPageLocator.ORDER_BUTTON)
        self.click(YaScooterOrderPageLocator.ACCEPT_ORDER_BUTTON)

    @allure.step("Проверить, что заказ создан")
    def is_order_created(self):
        return self.find(YaScooterOrderPageLocator.ORDER_COMPLETED_INFO)
