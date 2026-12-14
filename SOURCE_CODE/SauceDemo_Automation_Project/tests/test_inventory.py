# Module B: Product Inventory (TC-PROD-001 to 015)
import pytest
from config import config
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage, ProductDetailPage


def test_inventory_page_loads(inventory_page, driver):
    """TC-PROD-001: the inventory page is displayed after login."""
    assert "inventory.html" in driver.current_url
    assert inventory_page.get_title().lower() == "products"
    assert inventory_page.is_visible(InventoryPage.INVENTORY_LIST)


def test_product_count(inventory_page):
    """TC-PROD-002: six products are displayed."""
    assert len(inventory_page.get_product_names()) == 6


def test_product_names(inventory_page):
    """TC-PROD-003: all expected product names are shown and none is empty."""
    names = inventory_page.get_product_names()
    assert sorted(names) == sorted(config.PRODUCT_NAMES)


def test_product_prices(inventory_page):
    """TC-PROD-004: every product shows its expected price."""
    names = inventory_page.get_product_names()
    prices = inventory_page.get_product_prices()
    for index in range(len(names)):
        expected_price = config.PRODUCT_PRICES[names[index]]
        assert prices[index] == expected_price, names[index] + " has a wrong price"


@pytest.mark.regression
def test_add_one_product(inventory_page):
    """TC-PROD-005: adding one product makes the cart badge show 1."""
    inventory_page.add_to_cart(config.BACKPACK)
    assert inventory_page.get_cart_count() == 1


def test_add_multiple_products(inventory_page):
    """TC-PROD-006: adding three products makes the cart badge show 3."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.add_to_cart(config.BIKE_LIGHT)
    inventory_page.add_to_cart(config.BOLT_SHIRT)
    assert inventory_page.get_cart_count() == 3


def test_remove_product_from_inventory(inventory_page):
    """TC-PROD-007: removing one of two added products lowers the badge from 2 to 1."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.add_to_cart(config.BIKE_LIGHT)
    assert inventory_page.get_cart_count() == 2
    inventory_page.remove_from_cart(config.BACKPACK)
    assert inventory_page.get_cart_count() == 1


def test_sort_name_a_to_z(inventory_page):
    """TC-PROD-008: sorting A to Z orders names alphabetically."""
    # sort Z-A first so the A-Z sort changes something
    inventory_page.sort_by(InventoryPage.SORT_ZA)
    inventory_page.sort_by(InventoryPage.SORT_AZ)
    names = inventory_page.get_product_names()
    assert names == sorted(names)


def test_sort_name_z_to_a(inventory_page):
    """TC-PROD-009: sorting Z to A orders names in reverse alphabetical order."""
    inventory_page.sort_by(InventoryPage.SORT_ZA)
    names = inventory_page.get_product_names()
    assert names == sorted(names, reverse=True)


def test_sort_price_low_to_high(inventory_page):
    """TC-PROD-010: sorting low to high orders prices from smallest to largest."""
    inventory_page.sort_by(InventoryPage.SORT_LOW_HIGH)
    prices = inventory_page.get_product_prices()
    assert prices == sorted(prices)


def test_sort_price_high_to_low(inventory_page):
    """TC-PROD-011: sorting high to low orders prices from largest to smallest."""
    inventory_page.sort_by(InventoryPage.SORT_HIGH_LOW)
    prices = inventory_page.get_product_prices()
    assert prices == sorted(prices, reverse=True)


def test_product_descriptions(inventory_page):
    """TC-PROD-012: every product has a description (UI / data validation)."""
    descriptions = inventory_page.get_product_descriptions()
    assert len(descriptions) == 6
    for description in descriptions:
        assert description.strip() != ""


def test_cart_badge_after_refresh(inventory_page):
    """TC-PROD-013 (regression): the cart badge still shows 1 after refreshing the page."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.refresh()
    inventory_page.get_title()          # wait for the page to reload
    assert inventory_page.get_cart_count() == 1


def test_product_details_page(inventory_page, driver):
    """TC-PROD-014: the product details page shows the same name and price as the list."""
    inventory_page.open_product(config.BACKPACK)
    details_page = ProductDetailPage(driver)
    assert details_page.url_contains("inventory-item.html")
    assert details_page.get_name() == config.BACKPACK
    assert details_page.get_price() == config.PRODUCT_PRICES[config.BACKPACK]


def test_problem_user_product_images(inventory_page, driver):
    """TC-PROD-015 (special account): problem_user shows one image for every product."""
    standard_images = inventory_page.get_product_images()
    inventory_page.logout()
    LoginPage(driver).login("problem_user", config.PASSWORD)
    problem_images = InventoryPage(driver).get_product_images()
    assert len(set(standard_images)) == 6
    assert len(set(problem_images)) == 1
