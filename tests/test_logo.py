import allure
from pages.order_page import OrderPage


class TestLogo:
    @allure.title("Проверка перехода на главную страницу Самоката по клику на лого Самоката")
    def test_button_logo_scooter(self, driver):
        # Arrange
        order_page = OrderPage(driver)
        order_page.open()
        # Act
        order_page.click_on_logo_scooter()
        order_page.switch_to_last_tab()
        # Assert
        assert order_page.wait_url_changed_page_first()

    @allure.title("Проверка перехода на главную страницу Дзен по клику на лого Яндекса")
    def test_button_logo_yandex(self, driver):
        # Arrange
        order_page = OrderPage(driver)
        order_page.open()
        # Act
        order_page.click_on_logo_yandex()
        order_page.switch_to_last_tab()
        # Assert
        assert order_page.wait_url_changed_to_dzen()
