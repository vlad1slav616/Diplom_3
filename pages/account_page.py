import allure
from selenium.common.exceptions import (
    StaleElementReferenceException
)
from selenium.webdriver.support.wait import WebDriverWait

from locators import AccountPageLocators, LoginPageLocators
from pages.base_page import BasePage


class AccountPage(BasePage):

    def wait_profile_page_opened(self):
        return self.get_element(
            AccountPageLocators.PROFILE_NAME_INPUT,
            timeout=20
        )

    def wait_order_history_page_opened(self):
        return self.get_element(
            AccountPageLocators.ACTIVE_ORDER_HISTORY_LINK,
            timeout=20
        )

    @allure.step("Открыть историю заказов")
    def click_order_history_link(self):
        self.click_element(
            AccountPageLocators.ORDER_HISTORY_LINK
        )
        self.wait_order_history_page_opened()

    @allure.step("Выйти из аккаунта")
    def click_logout_button(self):
        self.click_element(
            AccountPageLocators.LOGOUT_BUTTON
        )
        self.get_element(
            LoginPageLocators.PAGE_TITLE,
            timeout=20
        )

    def order_is_in_history(self, order_number):
        expected_number = self.clean_number(
            order_number
        )

        def order_appeared(driver):
            try:
                elements = driver.find_elements(
                    *AccountPageLocators.ORDER_NUMBERS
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
            40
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
