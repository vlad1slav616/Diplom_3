from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (
        By.XPATH,
        ".//a[.//p[text()='Конструктор']]"
    )

    ORDER_FEED_LINK = (
        By.XPATH,
        ".//a[.//p[text()='Лента Заказов']]"
    )

    PERSONAL_ACCOUNT_LINK = (
        By.XPATH,
        ".//a[.//p[text()='Личный Кабинет']]"
    )


class LoginPageLocators:
    PAGE_TITLE = (
        By.XPATH,
        ".//*[self::h1 or self::h2][normalize-space()='Вход']"
    )

    EMAIL_INPUT = (
        By.XPATH,
        ".//label[text()='Email']/following-sibling::input"
    )

    PASSWORD_INPUT = (
        By.XPATH,
        ".//label[text()='Пароль']/following-sibling::input"
    )

    LOGIN_BUTTON = (
        By.XPATH,
        ".//button[text()='Войти']"
    )

    FORGOT_PASSWORD_LINK = (
        By.XPATH,
        ".//a[text()='Восстановить пароль']"
    )


class ForgotPasswordPageLocators:
    PAGE_TITLE = (
        By.XPATH,
        ".//*[self::h1 or self::h2]"
        "[normalize-space()='Восстановление пароля']"
    )

    EMAIL_INPUT = (
        By.XPATH,
        ".//input[@name='name']"
    )

    RECOVER_BUTTON = (
        By.XPATH,
        ".//button[contains(text(), 'Восстановить')]"
    )


class ResetPasswordPageLocators:
    PASSWORD_INPUT = (
        By.XPATH,
        ".//label[text()='Пароль']/following-sibling::input"
    )

    SHOW_PASSWORD_BUTTON = (
        By.XPATH,
        ".//label[text()='Пароль']"
        "/parent::div//div[contains(@class, 'input__icon')]"
    )

    ACTIVE_PASSWORD_FIELD = (
        By.XPATH,
        ".//label[text()='Пароль']"
        "/parent::div[contains(@class, 'input_status_active')]"
    )


class MainPageLocators:
    PAGE_TITLE = (
        By.XPATH,
        ".//*[self::h1 or self::h2]"
        "[normalize-space()='Соберите бургер']"
    )

    CONSTRUCTOR_AREA = (
        By.CSS_SELECTOR,
        "section[class*='BurgerConstructor_basket']"
    )

    ORDER_BUTTON = (
        By.XPATH,
        ".//button[text()='Оформить заказ']"
    )

    OPEN_MODAL = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened']"
    )

    CLOSE_MODAL_BUTTON = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] "
        "button[class*='Modal_modal__close']"
    )

    ORDER_NUMBER = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened'] "
        "h2[class*='text_type_digits-large']"
    )

    ORDER_MODAL_TEXT = (
        By.XPATH,
        ".//section[contains(@class, 'Modal_modal_opened')]"
        "//*[contains(text(), 'идентификатор заказа')]"
    )

    @staticmethod
    def ingredient_card(ingredient_name):
        return (
            By.XPATH,
            f".//a[.//p[text()='{ingredient_name}']]"
        )

    @staticmethod
    def ingredient_counter(ingredient_name):
        return (
            By.XPATH,
            f".//a[.//p[text()='{ingredient_name}']]"
            "//p[contains(@class, 'counter_counter__num')]"
        )

    @staticmethod
    def ingredient_name_in_modal(ingredient_name):
        return (
            By.XPATH,
            ".//section[contains(@class, 'Modal_modal_opened')]"
            f"//*[text()='{ingredient_name}']"
        )


class AccountPageLocators:
    PROFILE_NAME_INPUT = (
        By.XPATH,
        ".//label[text()='Имя']/following-sibling::input"
    )

    ORDER_HISTORY_LINK = (
        By.XPATH,
        ".//a[text()='История заказов']"
    )

    ACTIVE_ORDER_HISTORY_LINK = (
        By.XPATH,
        ".//a[text()='История заказов' "
        "and contains(@class, 'Account_link_active')]"
    )

    LOGOUT_BUTTON = (
        By.XPATH,
        ".//button[text()='Выход']"
    )

    ORDER_NUMBERS = (
        By.XPATH,
        ".//main//p["
        "contains(@class, 'text_type_digits-default') "
        "and starts-with(normalize-space(), '#')"
        "]"
    )


class FeedPageLocators:
    PAGE_TITLE = (
        By.XPATH,
        ".//*[self::h1 or self::h2]"
        "[normalize-space()='Лента заказов']"
    )

    ORDER_CARDS = (
        By.CSS_SELECTOR,
        "a[class*='OrderHistory_link']"
    )

    ORDER_NUMBERS = (
        By.XPATH,
        ".//main//p["
        "contains(@class, 'text_type_digits-default') "
        "and starts-with(normalize-space(), '#')"
        "]"
    )

    ORDER_MODAL = (
        By.CSS_SELECTOR,
        "section[class*='Modal_modal_opened']"
    )

    ALL_TIME_COUNTER = (
        By.XPATH,
        ".//p[text()='Выполнено за все время:']"
        "/following-sibling::p"
    )

    TODAY_COUNTER = (
        By.XPATH,
        ".//p[text()='Выполнено за сегодня:']"
        "/following-sibling::p"
    )

    ORDERS_IN_PROGRESS = (
        By.XPATH,
        ".//p[normalize-space()='В работе:']"
        "/following-sibling::ul[1]/li"
    )
