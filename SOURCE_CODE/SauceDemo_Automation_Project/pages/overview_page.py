from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.helpers import price_to_number, demo_pause


class OverviewPage(BasePage):
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    SUBTOTAL = (By.CSS_SELECTOR, ".summary_subtotal_label")
    TAX = (By.CSS_SELECTOR, ".summary_tax_label")
    TOTAL = (By.CSS_SELECTOR, ".summary_total_label")
    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")

    def get_item_names(self):
        names = []
        for element in self.find_all(self.ITEM_NAMES):
            names.append(element.text)
        return names

    def get_item_prices(self):
        prices = []
        for element in self.find_all(self.ITEM_PRICES):
            prices.append(price_to_number(element.text))
        return prices

    def get_subtotal(self):
        return price_to_number(self.get_text(self.SUBTOTAL))

    def get_tax(self):
        return price_to_number(self.get_text(self.TAX))

    def get_total(self):
        return price_to_number(self.get_text(self.TOTAL))

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)
        demo_pause()

    def click_finish(self):
        self.click(self.FINISH_BUTTON)
        demo_pause()


class CompletePage(BasePage):
    HEADER = (By.CSS_SELECTOR, ".complete-header")
    MESSAGE = (By.CSS_SELECTOR, ".complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def get_header(self):
        return self.get_text(self.HEADER)

    def get_message(self):
        return self.get_text(self.MESSAGE)

    def click_back_home(self):
        self.click(self.BACK_HOME_BUTTON)
        demo_pause()
