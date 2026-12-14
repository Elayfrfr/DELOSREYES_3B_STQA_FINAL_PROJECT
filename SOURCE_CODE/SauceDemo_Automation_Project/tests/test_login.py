# Module A: Login and Authentication (TC-LOGIN-001 to 012)
import pytest
from config import config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.regression
def test_login_valid_credentials(driver):
    """TC-LOGIN-001: valid username and password open the inventory page."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(config.USERNAME, config.PASSWORD)

    assert login_page.url_contains("inventory.html")
    assert InventoryPage(driver).get_title().lower() == "products"


# username, password, expected error text; id = test case ID
login_error_cases = [
    pytest.param("invalid_user", "secret_sauce", "do not match any user", id="TC-LOGIN-002"),
    pytest.param("standard_user", "wrong_password", "do not match any user", id="TC-LOGIN-003"),
    pytest.param("", "secret_sauce", "Username is required", id="TC-LOGIN-004"),
    pytest.param("standard_user", "", "Password is required", id="TC-LOGIN-005"),
    pytest.param("locked_out_user", "secret_sauce", "locked out", id="TC-LOGIN-006"),
    pytest.param("", "", "Username is required", id="TC-LOGIN-007"),
    pytest.param("STANDARD_USER", "secret_sauce", "do not match any user", id="TC-LOGIN-012"),
]


@pytest.mark.parametrize("username, password, expected_error", login_error_cases)
def test_login_rejected(driver, username, password, expected_error):
    """TC-LOGIN-002 to 007 and 012: invalid logins are rejected with the correct error message."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, password)

    assert expected_error in login_page.get_error_message()
    assert "inventory.html" not in driver.current_url


# special accounts: login only
special_user_cases = [
    pytest.param("problem_user", id="TC-LOGIN-008"),
    pytest.param("performance_glitch_user", id="TC-LOGIN-009"),
    pytest.param("error_user", id="TC-LOGIN-010"),
    pytest.param("visual_user", id="TC-LOGIN-011"),
]


@pytest.mark.parametrize("username", special_user_cases)
def test_login_special_accounts(driver, username):
    """TC-LOGIN-008 to 011: special accounts can log in and reach the inventory page."""
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(username, config.PASSWORD)

    assert login_page.url_contains("inventory.html")
    assert InventoryPage(driver).get_title().lower() == "products"
