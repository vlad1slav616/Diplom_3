import requests

from urls import Urls


REQUEST_TIMEOUT = 30


def register_user(user_data):
    return requests.post(
        Urls.CREATE_USER,
        json=user_data,
        timeout=REQUEST_TIMEOUT
    )


def remove_user(token):
    return requests.delete(
        Urls.DELETE_USER,
        headers={"Authorization": token},
        timeout=REQUEST_TIMEOUT
    )
