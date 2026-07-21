import allure

from locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):

    def wait_until_opened(self):
        return self.get_element(
            ForgotPasswordPageLocators.EMAIL_INPUT,
            timeout=20
        )

    @allure.step("Ввести электронную почту")
    def enter_email(self, email):
        self.enter_text(
            ForgotPasswordPageLocators.EMAIL_INPUT,
            email
        )

    @allure.step("Нажать кнопку Восстановить")
    def click_recover_button(self):
        self.move_to_element_and_click(
            ForgotPasswordPageLocators.RECOVER_BUTTON
        )
