# Module D: Checkout Information (TC-CHK-001 to 009)
# Module E: Checkout Overview (TC-OVR-001 to 006)
import pytest
from config import config


# ---- Module D ----
@pytest.mark.regression
def test_valid_customer_information(checkout_page):
    """TC-CHK-001: valid information opens the checkout overview page."""
    checkout_page.submit_information("Juan", "Dela Cruz", "1100")
    assert checkout_page.url_contains("checkout-step-two.html")


# first name, last name, postal code, expected error text
missing_field_cases = [
    pytest.param("", "Dela Cruz", "1100", "First Name is required", id="TC-CHK-002"),
    pytest.param("Juan", "", "1100", "Last Name is required", id="TC-CHK-003"),
    pytest.param("Juan", "Dela Cruz", "", "Postal Code is required", id="TC-CHK-004"),
    pytest.param("", "", "", "First Name is required", id="TC-CHK-005"),
]


@pytest.mark.parametrize("first_name, last_name, postal_code, expected_error", missing_field_cases)
def test_required_field_validation(checkout_page, driver, first_name, last_name, postal_code, expected_error):
    """TC-CHK-002 to 005: a missing required field shows the correct error."""
    checkout_page.submit_information(first_name, last_name, postal_code)
    assert expected_error in checkout_page.get_error_message()
    assert "checkout-step-two.html" not in driver.current_url


def test_numeric_postal_code(checkout_page):
    """TC-CHK-006: a numeric postal code is accepted."""
    checkout_page.submit_information("Juan", "Dela Cruz", "12345")
    assert checkout_page.url_contains("checkout-step-two.html")


def test_minimum_length_input(checkout_page):
    """TC-CHK-007 (boundary value): one-character values are accepted."""
    checkout_page.submit_information("A", "B", "1")
    assert checkout_page.url_contains("checkout-step-two.html")


def test_maximum_length_input(checkout_page):
    """TC-CHK-008 (boundary value): 100-character names and a 20-digit postal code are accepted."""
    long_name = "A" * 100
    checkout_page.submit_information(long_name, long_name, "1" * 20)
    assert checkout_page.url_contains("checkout-step-two.html")


def test_special_characters_input(checkout_page):
    """TC-CHK-009 (unusual input): special characters in the form are accepted."""
    checkout_page.submit_information("Jo@n", "Dela-Cruz!", "#1100")
    assert checkout_page.url_contains("checkout-step-two.html")


# ---- Module E (overview_page fixture: Backpack 29.99 + Bike Light 9.99) ----
def test_overview_item_list(overview_page):
    """TC-OVR-001: the overview lists the two selected products."""
    assert overview_page.get_item_names() == [config.BACKPACK, config.BIKE_LIGHT]


def test_overview_item_total(overview_page):
    """TC-OVR-002: item total equals the sum of the item prices."""
    prices = overview_page.get_item_prices()
    assert prices == [29.99, 9.99]
    assert round(sum(prices), 2) == overview_page.get_subtotal()


def test_overview_tax(overview_page):
    """TC-OVR-003: tax is 8% of the item total (allowing 1 cent for rounding)."""
    expected_tax = overview_page.get_subtotal() * config.TAX_RATE
    assert abs(overview_page.get_tax() - expected_tax) <= 0.01


def test_overview_final_total(overview_page):
    """TC-OVR-004: total = item total + tax."""
    expected_total = overview_page.get_subtotal() + overview_page.get_tax()
    assert abs(overview_page.get_total() - expected_total) <= 0.01


def test_overview_cancel(overview_page):
    """TC-OVR-005: Cancel returns to the inventory page."""
    overview_page.click_cancel()
    assert overview_page.url_contains("inventory.html")


@pytest.mark.regression
def test_overview_finish(overview_page):
    """TC-OVR-006: Finish completes the order."""
    overview_page.click_finish()
    assert overview_page.url_contains("checkout-complete.html")
