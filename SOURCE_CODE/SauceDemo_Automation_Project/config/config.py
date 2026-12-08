import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# failure screenshots go to the SCREENSHOTS folder of the submission if it exists,
# otherwise to a screenshots folder inside the project
SUBMISSION_SCREENSHOTS = os.path.join(os.path.dirname(os.path.dirname(PROJECT_ROOT)), "SCREENSHOTS")
if os.path.isdir(SUBMISSION_SCREENSHOTS):
    SCREENSHOT_DIR = SUBMISSION_SCREENSHOTS
else:
    SCREENSHOT_DIR = os.path.join(PROJECT_ROOT, "screenshots")

BASE_URL = "https://www.saucedemo.com/"
INVENTORY_URL = BASE_URL + "inventory.html"
BROWSER = "chrome"
TIMEOUT = 15            # seconds for the explicit waits

# demonstration mode (--slow-mo), off by default
SLOW_MO = False
SLOW_MO_SECONDS = 1

USERNAME = "standard_user"
PASSWORD = "secret_sauce"

# expected products and prices on the inventory page
PRODUCT_PRICES = {
    "Sauce Labs Backpack": 29.99,
    "Sauce Labs Bike Light": 9.99,
    "Sauce Labs Bolt T-Shirt": 15.99,
    "Sauce Labs Fleece Jacket": 49.99,
    "Sauce Labs Onesie": 7.99,
    "Test.allTheThings() T-Shirt (Red)": 15.99,
}
PRODUCT_NAMES = list(PRODUCT_PRICES.keys())

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"
BOLT_SHIRT = "Sauce Labs Bolt T-Shirt"

TAX_RATE = 0.08
