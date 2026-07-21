import allure

from locators import ResetPasswordPageLocators
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):

    def wait_until_opened(self):
        return self.get_element(
            ResetPasswordPageLocators.PASSWORD_INPUT,
            timeout=30
        )

    @allure.step("Нажать на кнопку показа пароля")
    def click_show_password_button(self):
        self.click_element(
            ResetPasswordPageLocators.SHOW_PASSWORD_BUTTON
        )

    def password_field_is_active(self):
        return self.get_element(
            ResetPasswordPageLocators.ACTIVE_PASSWORD_FIELD
        ).is_displayed()
