from selenium.webdriver.common.by import By
from config import config
from pages.base_page import BasePage
from utilities.helpers import demo_pause


class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.NAME, "password")                       # NAME locator
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.open_url(config.BASE_URL)

    def login(self, username, password):
        self.type_text(self.USERNAME, username)
        self.type_text(self.PASSWORD, password)
        demo_pause()
        self.click(self.LOGIN_BUTTON)
        demo_pause()

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)

    def is_login_button_visible(self):
        return self.is_visible(self.LOGIN_BUTTON, timeout=config.TIMEOUT)
