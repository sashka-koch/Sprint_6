import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    @allure.step("Открываем страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Находим элемент {locator}")
    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Находим все элементы {locator}")
    def find_all(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    @allure.step("Кликаем по элементу {locator}")
    def click(self, locator):
        self.find(locator).click()

    @allure.step("Вводим значение '{value}' в поле {locator}")
    def send_keys(self, locator, value):
        self.find(locator).send_keys(value)

    @allure.step("Получаем текст элемента {locator}")
    def get_text(self, locator):
        return self.find(locator).text
    
    @allure.step("Переключиться на последнее открытое окно")
    def switch_to_last_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])


    @allure.step("Получить текущий URL страницы")
    def get_current_url(self):
        return self.driver.current_url
