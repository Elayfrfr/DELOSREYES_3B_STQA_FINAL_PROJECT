from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.helpers import demo_pause


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def fill_information(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME, first_name)
        self.type_text(self.LAST_NAME, last_name)
        self.type_text(self.POSTAL_CODE, postal_code)
        demo_pause()

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)
        demo_pause()

    def submit_information(self, first_name, last_name, postal_code):
        """fill the form and click Continue"""
        self.fill_information(first_name, last_name, postal_code)
        self.click_continue()

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
