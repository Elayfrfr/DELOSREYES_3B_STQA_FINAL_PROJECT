# Module F, part 1: Order Completion (TC-ORD-001 to 003)
import pytest


@pytest.mark.regression
def test_order_confirmation_page(complete_page, driver):
    """TC-ORD-001: the confirmation page is displayed after finishing an order."""
    assert "checkout-complete.html" in driver.current_url
    assert "complete" in complete_page.get_title().lower()


def test_order_success_message(complete_page):
    """TC-ORD-002: the 'Thank you for your order' message is visible."""
    assert "thank you for your order" in complete_page.get_header().lower()
    assert complete_page.get_message().strip() != ""


def test_back_home_button(complete_page):
    """TC-ORD-003: Back Home returns to the inventory page."""
    complete_page.click_back_home()
    assert complete_page.url_contains("inventory.html")
