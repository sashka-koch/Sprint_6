import allure
from pages.base_page import BasePage
from locators.locators import YaScooterHomePageLocator, BasePageLocator


class HomePage(BasePage):

    @allure.step("Принять cookies")
    def accept_cookies(self):
        self.click(BasePageLocator.COOKIE_ACCEPT_BUTTON)

    @allure.step("Нажать кнопку Заказать")
    def click_order_button(self, button):
        self.click(button)

    @allure.step("Открыть вопрос FAQ №{number}")
    def open_faq_question(self, number):
        self.click(YaScooterHomePageLocator.FAQ_QUESTION_BUTTON(number))

    def get_faq_answer(self, number):
        return self.get_text(YaScooterHomePageLocator.FAQ_ANSWER(number))
