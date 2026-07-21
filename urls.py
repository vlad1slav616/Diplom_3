class Urls:
    BASE_URL = "https://stellarburgers.education-services.ru"

    LOGIN_PAGE = f"{BASE_URL}/login"
    FORGOT_PASSWORD_PAGE = f"{BASE_URL}/forgot-password"
    RESET_PASSWORD_PAGE = f"{BASE_URL}/reset-password"
    PROFILE_PAGE = f"{BASE_URL}/account/profile"
    ORDER_HISTORY_PAGE = f"{BASE_URL}/account/order-history"
    ORDER_FEED_PAGE = f"{BASE_URL}/feed"

    CREATE_USER = f"{BASE_URL}/api/auth/register"
    DELETE_USER = f"{BASE_URL}/api/auth/user"
