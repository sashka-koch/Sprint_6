import allure


@allure.feature("Редиректы")
class TestRedirects:

    def test_yandex_logo_redirect(self, home_page):
        home_page.click_yandex_logo()
        home_page.switch_to_new_window()

        assert home_page.is_dzen_opened()
