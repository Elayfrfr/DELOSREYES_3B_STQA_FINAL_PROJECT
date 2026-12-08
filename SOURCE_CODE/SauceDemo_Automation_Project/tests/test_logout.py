# Module F, part 2: Logout and Access Control (TC-ORD-004 to 006)
from config import config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_logout(inventory_page, driver):
    """TC-ORD-004: logging out returns to the login page."""
    inventory_page.logout()
    login_page = LoginPage(driver)
    assert login_page.is_login_button_visible()
    assert driver.current_url == config.BASE_URL


def test_inventory_access_after_logout(inventory_page, driver):
    """TC-ORD-005 (access control): opening the inventory URL after logout is denied."""
    inventory_page.logout()
    LoginPage(driver).is_login_button_visible()      # wait for the login page
    driver.get(config.INVENTORY_URL)

    login_page = LoginPage(driver)
    assert login_page.is_login_button_visible()
    assert "logged in" in login_page.get_error_message()
    assert not login_page.is_visible(InventoryPage.INVENTORY_LIST)


def test_browser_back_after_logout(inventory_page, driver):
    """TC-ORD-006 (access control): the browser Back button does not restore the session."""
    inventory_page.logout()
    login_page = LoginPage(driver)
    login_page.is_login_button_visible()             # wait for the login page
    login_page.go_back()

    assert login_page.is_login_button_visible()
    assert not login_page.is_visible(InventoryPage.INVENTORY_LIST)
