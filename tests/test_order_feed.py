from data import BUN_NAME, SAUCE_NAME
from locators import FeedPageLocators
from pages.account_page import AccountPage
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


class TestOrderFeed:

    def create_order(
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

        main_page.close_modal()

        return order_number

    def test_click_order_opens_order_modal(
        self,
        browser
    ):
        feed_page = FeedPage(browser)

        feed_page.open_feed_page()
        feed_page.open_first_order()

        assert feed_page.order_modal_is_open()

    def test_new_order_is_in_history_and_feed(
        self,
        browser,
        user
    ):
        order_number = self.create_order(
            browser,
            user
        )

        account_page = AccountPage(browser)
        feed_page = FeedPage(browser)

        account_page.click_personal_account_link()
        account_page.click_order_history_link()

        order_in_history = (
            account_page.order_is_in_history(
                order_number
            )
        )

        feed_page.open_feed_page()

        order_in_feed = (
            feed_page.order_is_in_feed(
                order_number
            )
        )

        assert order_in_history
        assert order_in_feed

    def test_all_time_counter_increases(
        self,
        browser,
        user
    ):
        feed_page = FeedPage(browser)

        feed_page.open_feed_page()

        counter_before = (
            feed_page.get_all_time_counter()
        )

        self.create_order(
            browser,
            user
        )

        feed_page.open_feed_page()

        assert feed_page.counter_increased(
            FeedPageLocators.ALL_TIME_COUNTER,
            counter_before
        )

    def test_today_counter_increases(
        self,
        browser,
        user
    ):
        feed_page = FeedPage(browser)

        feed_page.open_feed_page()

        counter_before = (
            feed_page.get_today_counter()
        )

        self.create_order(
            browser,
            user
        )

        feed_page.open_feed_page()

        assert feed_page.counter_increased(
            FeedPageLocators.TODAY_COUNTER,
            counter_before
        )

    def test_new_order_appears_in_progress(
        self,
        browser,
        user
    ):
        order_number = self.create_order(
            browser,
            user
        )

        feed_page = FeedPage(browser)
        feed_page.open_feed_page()

        assert feed_page.order_is_in_progress(
            order_number
        )
