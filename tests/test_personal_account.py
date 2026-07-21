from pages.account_page import AccountPage
from pages.login_page import LoginPage
from urls import Urls


class TestPersonalAccount:

    def test_personal_account_link_opens_profile(
        self,
        browser,
        user
    ):
        login_page = LoginPage(browser)
        account_page = AccountPage(browser)

        login_page.open_login_page()
        login_page.login(
            user["email"],
            user["password"]
        )

        account_page.click_personal_account_link()
        account_page.wait_profile_page_opened()

        assert (
            account_page.get_current_url()
            == Urls.PROFILE_PAGE
        )

    def test_order_history_link_opens_history(
        self,
        browser,
        user
    ):
        login_page = LoginPage(browser)
        account_page = AccountPage(browser)

        login_page.open_login_page()
        login_page.login(
            user["email"],
            user["password"]
        )

        account_page.click_personal_account_link()
        account_page.click_order_history_link()

        assert (
            account_page.get_current_url()
            == Urls.ORDER_HISTORY_PAGE
        )

    def test_logout_returns_user_to_login_page(
        self,
        browser,
        user
    ):
        login_page = LoginPage(browser)
        account_page = AccountPage(browser)

        login_page.open_login_page()
        login_page.login(
            user["email"],
            user["password"]
        )

        account_page.click_personal_account_link()
        account_page.click_logout_button()

        assert (
            account_page.get_current_url()
            == Urls.LOGIN_PAGE
        )
