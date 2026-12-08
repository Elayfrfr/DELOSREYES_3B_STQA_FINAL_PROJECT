from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from utilities.helpers import make_button_id, price_to_number, demo_pause


class InventoryPage(BasePage):
    INVENTORY_LIST = (By.CSS_SELECTOR, ".inventory_list")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    PRODUCT_DESCRIPTIONS = (By.CSS_SELECTOR, ".inventory_item_desc")
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")

    # values of the sort options
    SORT_AZ = "az"
    SORT_ZA = "za"
    SORT_LOW_HIGH = "lohi"
    SORT_HIGH_LOW = "hilo"

    def get_product_names(self):
        names = []
        for element in self.find_all(self.PRODUCT_NAMES):
            names.append(element.text)
        return names

    def get_product_prices(self):
        prices = []
        for element in self.find_all(self.PRODUCT_PRICES):
            prices.append(price_to_number(element.text))
        return prices

    def get_product_descriptions(self):
        descriptions = []
        for element in self.find_all(self.PRODUCT_DESCRIPTIONS):
            descriptions.append(element.text)
        return descriptions

    def add_to_cart(self, product_name):
        self.click((By.ID, make_button_id("add-to-cart", product_name)))
        demo_pause()

    def remove_from_cart(self, product_name):
        self.click((By.ID, make_button_id("remove", product_name)))
        demo_pause()

    def sort_by(self, sort_value):
        dropdown = Select(self.find(self.SORT_DROPDOWN))
        dropdown.select_by_value(sort_value)
        demo_pause()
