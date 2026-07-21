import pytest
from selenium import webdriver

from api.user_api import register_user, remove_user
from helpers import make_user_data


@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    if request.param == "chrome":
        options = webdriver.ChromeOptions()
        options.add_experimental_option(
            "excludeSwitches",
            ["enable-logging"]
        )
        browser_instance = webdriver.Chrome(
            options=options
        )
    else:
        browser_instance = webdriver.Firefox()

    browser_instance.set_window_size(1920, 1080)

    yield browser_instance

    browser_instance.quit()


@pytest.fixture
def user():
    user_data = make_user_data()
    response = register_user(user_data)
    response.raise_for_status()

    access_token = response.json()["accessToken"]
    user_data["token"] = access_token

    yield user_data

    remove_user(access_token)
