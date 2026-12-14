# Supplementary verification only. This is NOT one of the 57 test cases.
# It fails once on purpose so that the automatic failure screenshot can be checked.
from pages.login_page import LoginPage


def test_screenshot_demo_failure(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.is_login_button_visible()
    assert "inventory.html" in driver.current_url, "intentional failure for the screenshot demonstration"
