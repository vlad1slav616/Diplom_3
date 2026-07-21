import random
import string


def make_random_string(length=10):
    alphabet = string.ascii_lowercase + string.digits

    return "".join(
        random.choice(alphabet)
        for _ in range(length)
    )


def make_user_data():
    random_part = make_random_string()

    return {
        "email": f"test_{random_part}@yandex.ru",
        "password": f"password_{random_part}",
        "name": f"user_{random_part}",
    }
