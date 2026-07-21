import allure
from selenium.common.exceptions import (
    TimeoutException,
    WebDriverException
)
from selenium.webdriver.support.wait import WebDriverWait

from locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    def wait_until_opened(self):
        return self.get_element(
            MainPageLocators.PAGE_TITLE,
            timeout=20
        )

    @allure.step("Открыть карточку ингредиента")
    def open_ingredient(self, ingredient_name):
        self.click_element(
            MainPageLocators.ingredient_card(
                ingredient_name
            )
        )

    def ingredient_modal_is_open(self, ingredient_name):
        return self.get_element(
            MainPageLocators.ingredient_name_in_modal(
                ingredient_name
            )
        ).is_displayed()

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click_element(
            MainPageLocators.CLOSE_MODAL_BUTTON
        )
        self.wait_element_disappears(
            MainPageLocators.OPEN_MODAL
        )

    def modal_is_closed(self):
        return self.wait_element_disappears(
            MainPageLocators.OPEN_MODAL
        )

    def get_ingredient_counter(self, ingredient_name):
        counter = self.browser.find_elements(
            *MainPageLocators.ingredient_counter(
                ingredient_name
            )
        )

        if not counter:
            return 0

        return int(counter[0].text)

    @allure.step("Добавить ингредиент в конструктор")
    def add_ingredient(self, ingredient_name):
        old_counter = self.get_ingredient_counter(
            ingredient_name
        )

        ingredient = MainPageLocators.ingredient_card(
            ingredient_name
        )

        try:
            self.drag_and_drop(
                ingredient,
                MainPageLocators.CONSTRUCTOR_AREA
            )
            self.wait_counter_changes(
                ingredient_name,
                old_counter,
                timeout=3
            )
        except (TimeoutException, WebDriverException):
            self.drag_and_drop_js(
                ingredient,
                MainPageLocators.CONSTRUCTOR_AREA
            )
            self.wait_counter_changes(
                ingredient_name,
                old_counter,
                timeout=7
            )

    def wait_counter_changes(
        self,
        ingredient_name,
        old_counter,
        timeout
    ):
        return WebDriverWait(
            self.browser,
            timeout
        ).until(
            lambda driver:
            self.get_ingredient_counter(
                ingredient_name
            ) > old_counter
        )

    @allure.step("Нажать кнопку Оформить заказ")
    def click_order_button(self):
        self.click_element(
            MainPageLocators.ORDER_BUTTON
        )

    def get_order_number(self):
        self.get_element(
            MainPageLocators.ORDER_MODAL_TEXT,
            timeout=30
        )

        def order_number_is_ready(driver):
            number = driver.find_element(
                *MainPageLocators.ORDER_NUMBER
            ).text

            if number.isdigit() and number != "9999":
                return number

            return False

        return WebDriverWait(
            self.browser,
            30
        ).until(
            order_number_is_ready
        )
