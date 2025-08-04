import allure
from data import Data
from helpers import Helper
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:
    @allure.title("Тест успешного создания заказа")
    @allure.description("Тест успешного создания заказа через верхнюю кнопку")
    def test_order_via_top_button(self, driver):
        # Arrange
        main_page = MainPage(driver)
        main_page.open()
        order_page = OrderPage(driver)

        # Act
        main_page.click_on_top_button_order()
        order_page.customer_data_entry(Data.NAME_FIRST, Data.SURNAME_FIRST, Data.ADDRESS_FIRST, Helper.generate_phone_number())
        order_page.order_data_entry(Data.CALENDAR_FIRST, Data.PERIODS_FIRST)
        order_page.order_confirmation()
        order_popup = order_page.order_window()

        # Assert
        assert order_popup.is_displayed(), "Вплывающее окно подтверждения не появилось."

    @allure.title("Тест успешного создания заказа")
    @allure.description("Тест успешного создания заказа через нижнюю кнопку")
    def test_order_via_bottom_button(self, driver):
        # Arrange
        main_page = MainPage(driver)
        main_page.open()
        order_page = OrderPage(driver)

        # Act
        main_page.click_on_bottom_button_order()
        order_page.customer_data_entry(Data.NAME_SECOND, Data.SURNAME_SECOND, Data.ADDRESS_SECOND, Helper.generate_phone_number())
        order_page.order_data_entry(Data.CALENDAR_SECOND, Data.PERIODS_SECOND)
        order_page.order_confirmation()
        order_popup = order_page.order_window()

        # Assert
        assert order_popup.is_displayed(), "Вплывающее окно подтверждения не появилось."
