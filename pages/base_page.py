import allure
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from locators import HeaderLocators
from urls import Urls


class BasePage:
    DEFAULT_TIMEOUT = 10

    def __init__(self, browser):
        self.browser = browser
        self.start_url = Urls.BASE_URL

    @allure.step("Открыть страницу")
    def open(self, url=None):
        self.browser.get(url or self.start_url)

    def get_element(self, locator, timeout=None):
        return WebDriverWait(
            self.browser,
            timeout or self.DEFAULT_TIMEOUT
        ).until(
            EC.visibility_of_element_located(locator)
        )

    def get_elements(self, locator, timeout=None):
        return WebDriverWait(
            self.browser,
            timeout or self.DEFAULT_TIMEOUT
        ).until(
            EC.presence_of_all_elements_located(locator)
        )

    @allure.step("Нажать на элемент")
    def click_element(self, locator):
        element = WebDriverWait(
            self.browser,
            self.DEFAULT_TIMEOUT
        ).until(
            EC.element_to_be_clickable(locator)
        )

        self.browser.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element
        )
        self.browser.execute_script(
            "arguments[0].click();",
            element
        )

    @allure.step("Навести курсор и нажать на элемент")
    def move_to_element_and_click(self, locator):
        element = self.get_element(locator)

        ActionChains(self.browser).move_to_element(
            element
        ).click().perform()

    @allure.step("Ввести текст")
    def enter_text(self, locator, value):
        field = self.get_element(locator)
        field.clear()
        field.send_keys(value)

    def get_element_text(self, locator, timeout=None):
        return self.get_element(locator, timeout).text

    def get_elements_text(self, locator):
        for _ in range(3):
            try:
                elements = self.browser.find_elements(
                    *locator
                )
                return [
                    element.text
                    for element in elements
                ]
            except StaleElementReferenceException:
                continue

        return []

    def wait_url_contains(self, text, timeout=None):
        return WebDriverWait(
            self.browser,
            timeout or self.DEFAULT_TIMEOUT
        ).until(
            EC.url_contains(text)
        )

    def wait_url_is(self, url, timeout=None):
        expected_url = url.rstrip("/")

        return WebDriverWait(
            self.browser,
            timeout or self.DEFAULT_TIMEOUT
        ).until(
            lambda driver:
            driver.current_url.rstrip("/")
            == expected_url
        )

    def wait_element_disappears(self, locator, timeout=None):
        return WebDriverWait(
            self.browser,
            timeout or self.DEFAULT_TIMEOUT
        ).until(
            EC.invisibility_of_element_located(locator)
        )

    def get_current_url(self):
        return self.browser.current_url

    def refresh_page(self):
        self.browser.refresh()

    def drag_and_drop(self, source_locator, target_locator):
        source = self.get_element(source_locator)
        target = self.get_element(target_locator)

        ActionChains(self.browser).drag_and_drop(
            source,
            target
        ).perform()

    def drag_and_drop_js(self, source_locator, target_locator):
        source = self.get_element(source_locator)
        target = self.get_element(target_locator)

        script = '''
        const source = arguments[0];
        const target = arguments[1];
        const data = new DataTransfer();

        const sendEvent = (element, eventName) => {
            const event = new DragEvent(eventName, {
                bubbles: true,
                cancelable: true,
                dataTransfer: data
            });
            element.dispatchEvent(event);
        };

        sendEvent(source, 'dragstart');
        sendEvent(target, 'dragenter');
        sendEvent(target, 'dragover');
        sendEvent(target, 'drop');
        sendEvent(source, 'dragend');
        '''

        self.browser.execute_script(
            script,
            source,
            target
        )

    @allure.step("Перейти в конструктор")
    def click_constructor_link(self):
        self.click_element(
            HeaderLocators.CONSTRUCTOR_LINK
        )

    @allure.step("Перейти в ленту заказов")
    def click_order_feed_link(self):
        self.click_element(
            HeaderLocators.ORDER_FEED_LINK
        )

    @allure.step("Перейти в личный кабинет")
    def click_personal_account_link(self):
        self.click_element(
            HeaderLocators.PERSONAL_ACCOUNT_LINK
        )
