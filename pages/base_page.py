import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.driver.maximize_window()

    @allure.step("Получить адрес текущей страницы")
    def get(self, url):
        self.driver.get(url)

    @allure.step("Прокрутка страницы до элемента")
    def scroll_to_the_element(self, locator):
        self.driver.execute_script("arguments[0].scrollIntoView();", locator)

    @allure.step("Найти элемент")
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Принудительный клик на элемент")
    def js_click_on_element(self, element):
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Поиск и клик на элемент")
    def click_on_element(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step("Поиск элемента и заполнение поля")
    def fill_input(self, locator, text):
        self.driver.find_element(*locator).send_keys(text)

    @allure.step("Ожидание видимости элемента")
    def wait_to_be_visible(self, locator):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    @allure.step("Прокрутка страницы до нужного элемента")
    def scroll_and_find_the_element(self, locator):
        # Сначала находим элемент по локатору
        element = self.find_element(locator)
        # Затем выполняем прокрутку до элемента
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Клик на загружаемый элемент")
    def wait_expected_url(self, url):
        return WebDriverWait(self.driver, 10).until(EC.url_to_be(url))

    @allure.step("Изменение адреса страницы")
    def wait_url_changed(self, url):
        return WebDriverWait(self.driver, 10).until(EC.url_changes(url))

    @allure.step("Переключение на последнюю открытую вкладку")
    def switch_to_last_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])
