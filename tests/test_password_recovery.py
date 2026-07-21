from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.reset_password_page import ResetPasswordPage
from urls import Urls


class TestPasswordRecovery:

    def test_click_forgot_password_opens_recovery_page(
        self,
        browser
    ):
        login_page = LoginPage(browser)
        forgot_page = ForgotPasswordPage(browser)

        login_page.open_login_page()
        login_page.click_forgot_password_link()
        forgot_page.wait_until_opened()

        assert (
            forgot_page.get_current_url()
            == Urls.FORGOT_PASSWORD_PAGE
        )

    def test_user_can_open_reset_password_page(
        self,
        browser,
        user
    ):
        forgot_page = ForgotPasswordPage(browser)
        reset_page = ResetPasswordPage(browser)

        forgot_page.open(
            Urls.FORGOT_PASSWORD_PAGE
        )
        forgot_page.wait_until_opened()
        forgot_page.enter_email(
            user["email"]
        )
        forgot_page.click_recover_button()
        reset_page.wait_until_opened()

        assert (
            reset_page.get_current_url()
            == Urls.RESET_PASSWORD_PAGE
        )

    def test_show_password_button_activates_field(
        self,
        browser,
        user
    ):
        forgot_page = ForgotPasswordPage(browser)
        reset_page = ResetPasswordPage(browser)

        forgot_page.open(
            Urls.FORGOT_PASSWORD_PAGE
        )
        forgot_page.wait_until_opened()
        forgot_page.enter_email(
            user["email"]
        )
        forgot_page.click_recover_button()
        reset_page.wait_until_opened()

        reset_page.click_show_password_button()

        assert reset_page.password_field_is_active()
