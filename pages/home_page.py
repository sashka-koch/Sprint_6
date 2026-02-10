import allure
from pages.base_page import BasePage
from locators.locators import YaScooterHomePageLocator, BasePageLocator


class HomePage(BasePage):

    @allure.step("Принять cookies")
    def accept_cookies(self):
        self.click(BasePageLocator.COOKIE_ACCEPT_BUTTON)

    @allure.step("Нажать кнопку 'Заказать'")
    def click_order_button(self, button):
        self.click(button)

    @allure.step("Открыть вопрос FAQ №{number}")
    def open_faq_question(self, number):
        self.click(YaScooterHomePageLocator.FAQ_QUESTION_BUTTON(number))

    @allure.step("Получить ответ FAQ №{number}")
    def get_faq_answer(self, number):
        return self.get_text(YaScooterHomePageLocator.FAQ_ANSWER(number))

    @allure.step("Кликнуть по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click(BasePageLocator.YANDEX_SITE_BUTTON)
    
    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self):
        self.switch_to_last_window()

    @allure.step("Проверить, что открыт Dzen")
    def is_dzen_opened(self):
        return "dzen.ru" in self.get_current_url()

