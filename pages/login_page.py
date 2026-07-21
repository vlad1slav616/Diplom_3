import allure

from locators import LoginPageLocators, MainPageLocators
from pages.base_page import BasePage
from urls import Urls


class LoginPage(BasePage):

    def wait_until_opened(self):
        return self.get_element(
            LoginPageLocators.PAGE_TITLE
        )

    @allure.step("Открыть страницу входа")
    def open_login_page(self):
        self.open(Urls.LOGIN_PAGE)
        self.wait_until_opened()

    @allure.step("Войти в аккаунт")
    def login(self, email, password):
        self.enter_text(
            LoginPageLocators.EMAIL_INPUT,
            email
        )
        self.enter_text(
            LoginPageLocators.PASSWORD_INPUT,
            password
        )
        self.click_element(
            LoginPageLocators.LOGIN_BUTTON
        )
        self.get_element(
            MainPageLocators.PAGE_TITLE,
            timeout=20
        )

    @allure.step("Нажать Восстановить пароль")
    def click_forgot_password_link(self):
        self.click_element(
            LoginPageLocators.FORGOT_PASSWORD_LINK
        )
