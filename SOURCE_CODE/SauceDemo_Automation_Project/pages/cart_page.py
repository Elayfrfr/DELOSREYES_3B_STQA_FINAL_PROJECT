from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utilities.helpers import make_button_id, price_to_number, demo_pause


class CartPage(BasePage):
    ITEM_NAMES = (By.XPATH, "//div[contains(@class,'inventory_item_name')]")   # XPath locator
    ITEM_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    ITEM_QUANTITIES = (By.CSS_SELECTOR, ".cart_quantity")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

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

    def get_item_quantities(self):
        quantities = []
        for element in self.find_all(self.ITEM_QUANTITIES):
            quantities.append(element.text)
        return quantities

    def remove_item(self, product_name):
        self.click((By.ID, make_button_id("remove", product_name)))
        demo_pause()

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)
        demo_pause()

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        demo_pause()
