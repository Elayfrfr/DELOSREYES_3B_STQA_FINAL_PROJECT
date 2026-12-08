from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from config import config
from utilities.helpers import demo_pause


class BasePage:
    TITLE = (By.CSS_SELECTOR, ".title")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, config.TIMEOUT)   # explicit wait

    def open_url(self, url):
        self.driver.get(url)
        demo_pause()

    def go_back(self):
        self.driver.back()

    def refresh(self):
        self.driver.refresh()

    def find(self, locator):
        """wait until the element is visible, then return it"""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """list of elements (can be empty); waits for the page title first"""
        self.find(self.TITLE)
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        return self.find(locator).text

    def is_visible(self, locator, timeout=3):
        """True if the element is visible within timeout seconds, else False"""
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def url_contains(self, text):
        """True if the URL contains the text"""
        try:
            self.wait.until(EC.url_contains(text))
            return True
        except TimeoutException:
            return False

    def get_title(self):
        return self.get_text(self.TITLE)

    def get_cart_count(self):
        """number on the cart badge, 0 when there is no badge"""
        badges = self.driver.find_elements(*self.CART_BADGE)
        if len(badges) == 0:
            return 0
        return int(badges[0].text)

    def open_cart(self):
        self.click(self.CART_LINK)
        demo_pause()

    def logout(self):
        self.click(self.MENU_BUTTON)
        demo_pause()
        self.click(self.LOGOUT_LINK)
        demo_pause()
