import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from config import config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.overview_page import OverviewPage, CompletePage
from utilities.helpers import take_screenshot, demo_pause


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default=config.BROWSER,
                     help="chrome (default) or firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="run the browser without a visible window")
    parser.addoption("--slow-mo", action="store_true", default=False,
                     help="demonstration mode: short visible pauses at important actions")


@pytest.fixture
def driver(request):
    """one new browser for each test"""
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")
    config.SLOW_MO = request.config.getoption("--slow-mo")

    if browser_name == "firefox":
        firefox_options = FirefoxOptions()
        if headless:
            firefox_options.add_argument("-headless")
        browser = webdriver.Firefox(options=firefox_options)
        browser.maximize_window()
    else:
        chrome_options = ChromeOptions()
        chrome_options.add_argument("--start-maximized")
        if headless:
            chrome_options.add_argument("--headless=new")
            chrome_options.add_argument("--window-size=1920,1080")
        # turn off the Chrome password pop-ups
        chrome_options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        })
        browser = webdriver.Chrome(options=chrome_options)

    # the screenshot hook reads the browser from the test item
    request.node.browser = browser

    yield browser       # the test runs here
    demo_pause()
    browser.quit()      # teardown


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """take a screenshot when a test phase fails"""
    outcome = yield
    report = outcome.get_result()
    if report.failed:
        browser = getattr(item, "browser", None)
        if browser is not None:
            take_screenshot(browser, item.name + "_" + report.when)


@pytest.fixture
def inventory_page(driver):
    """logged in as standard_user, on the Products page"""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(config.USERNAME, config.PASSWORD)
    products_page = InventoryPage(driver)
    products_page.get_title()       # wait for the Products page
    return products_page


@pytest.fixture
def checkout_page(inventory_page, driver):
    """Backpack in the cart, on the checkout information page"""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.open_cart()
    CartPage(driver).click_checkout()
    info_page = CheckoutPage(driver)
    info_page.get_title()
    return info_page


@pytest.fixture
def overview_page(inventory_page, driver):
    """Backpack and Bike Light ordered, on the overview page"""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.add_to_cart(config.BIKE_LIGHT)
    inventory_page.open_cart()
    CartPage(driver).click_checkout()
    info_page = CheckoutPage(driver)
    info_page.submit_information("Juan", "Dela Cruz", "1100")
    summary_page = OverviewPage(driver)
    summary_page.get_title()
    return summary_page


@pytest.fixture
def complete_page(overview_page, driver):
    """order finished, on the confirmation page"""
    overview_page.click_finish()
    done_page = CompletePage(driver)
    done_page.get_title()
    return done_page
