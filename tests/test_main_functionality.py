from data import BUN_NAME, SAUCE_NAME
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import Urls


class TestMainFunctionality:

    def test_constructor_link_opens_main_page(
        self,
        browser
    ):
        main_page = MainPage(browser)

        main_page.open(
            Urls.ORDER_FEED_PAGE
        )
        main_page.click_constructor_link()
        main_page.wait_until_opened()

        assert (
            main_page.get_current_url().rstrip("/")
            == Urls.BASE_URL
        )

    def test_order_feed_link_opens_feed(
        self,
        browser
    ):
        main_page = MainPage(browser)
        feed_page = FeedPage(browser)

        main_page.open()
        main_page.wait_until_opened()
        main_page.click_order_feed_link()
        feed_page.wait_until_opened()

        assert (
            main_page.get_current_url()
            == Urls.ORDER_FEED_PAGE
        )

    def test_click_ingredient_opens_modal(
        self,
        browser
    ):
        main_page = MainPage(browser)

        main_page.open()
        main_page.open_ingredient(
            SAUCE_NAME
        )

        assert main_page.ingredient_modal_is_open(
            SAUCE_NAME
        )

    def test_close_button_closes_ingredient_modal(
        self,
        browser
    ):
        main_page = MainPage(browser)

        main_page.open()
        main_page.open_ingredient(
            SAUCE_NAME
        )
        main_page.close_modal()

        assert main_page.modal_is_closed()

    def test_ingredient_counter_increases_after_drag(
        self,
        browser
    ):
        main_page = MainPage(browser)

        main_page.open()

        counter_before = (
            main_page.get_ingredient_counter(
                SAUCE_NAME
            )
        )

        main_page.add_ingredient(
            SAUCE_NAME
        )

        counter_after = (
            main_page.get_ingredient_counter(
                SAUCE_NAME
            )
        )

        assert counter_after == counter_before + 1

    def test_authorized_user_can_create_order(
        self,
        browser,
        user
    ):
        login_page = LoginPage(browser)
        main_page = MainPage(browser)

        login_page.open_login_page()
        login_page.login(
            user["email"],
            user["password"]
        )

        main_page.add_ingredient(
            BUN_NAME
        )
        main_page.add_ingredient(
            SAUCE_NAME
        )
        main_page.click_order_button()

        order_number = (
            main_page.get_order_number()
        )

        assert order_number.isdigit()
