import allure
from selenium.common.exceptions import (
    StaleElementReferenceException
)
from selenium.webdriver.support.wait import WebDriverWait

from locators import FeedPageLocators
from pages.base_page import BasePage
from urls import Urls


class FeedPage(BasePage):

    def wait_until_opened(self):
        return self.get_element(
            FeedPageLocators.PAGE_TITLE,
            timeout=20
        )

    @allure.step("Открыть ленту заказов")
    def open_feed_page(self):
        self.open(Urls.ORDER_FEED_PAGE)
        self.wait_until_opened()

    @allure.step("Открыть первый заказ")
    def open_first_order(self):
        self.click_element(
            FeedPageLocators.ORDER_CARDS
        )

    def order_modal_is_open(self):
        return self.get_element(
            FeedPageLocators.ORDER_MODAL
        ).is_displayed()

    def get_all_time_counter(self):
        return int(
            self.get_element_text(
                FeedPageLocators.ALL_TIME_COUNTER
            )
        )

    def get_today_counter(self):
        return int(
            self.get_element_text(
                FeedPageLocators.TODAY_COUNTER
            )
        )

    def counter_increased(self, locator, old_value):
        def counter_changed(driver):
            try:
                value = driver.find_element(
                    *locator
                ).text

                return int(value) > old_value
            except (
                StaleElementReferenceException,
                ValueError
            ):
                return False

        return WebDriverWait(
            self.browser,
            35
        ).until(counter_changed)

    def order_is_in_feed(self, order_number):
        return self.wait_for_order(
            FeedPageLocators.ORDER_NUMBERS,
            order_number,
            timeout=50
        )

    def order_is_in_progress(self, order_number):
        return self.wait_for_order(
            FeedPageLocators.ORDERS_IN_PROGRESS,
            order_number,
            timeout=60
        )

    def wait_for_order(
        self,
        locator,
        order_number,
        timeout
    ):
        expected_number = self.clean_number(
            order_number
        )

        def order_appeared(driver):
            try:
                elements = driver.find_elements(
                    *locator
                )

                numbers = [
                    self.clean_number(element.text)
                    for element in elements
                ]

                return expected_number in numbers
            except StaleElementReferenceException:
                return False

        return WebDriverWait(
            self.browser,
            timeout
        ).until(order_appeared)

    @staticmethod
    def clean_number(number):
        digits = ""

        for symbol in str(number):
            if symbol.isdigit():
                digits += symbol

        if digits == "":
            return ""

        return str(int(digits))
