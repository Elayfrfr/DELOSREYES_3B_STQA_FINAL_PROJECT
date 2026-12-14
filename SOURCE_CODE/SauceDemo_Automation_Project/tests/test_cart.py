# Module C: Shopping Cart (TC-CART-001 to 009)
from config import config
from pages.cart_page import CartPage


def test_open_cart(inventory_page, driver):
    """TC-CART-001: clicking the cart icon opens the cart page."""
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    assert cart_page.url_contains("cart.html")
    assert cart_page.get_title().lower() == "your cart"


def test_selected_product_in_cart(inventory_page, driver):
    """TC-CART-002: the product that was added is the product shown in the cart."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.open_cart()
    assert CartPage(driver).get_item_names() == [config.BACKPACK]


def test_product_price_in_cart(inventory_page, driver):
    """TC-CART-003: the cart shows the correct price of the product."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.open_cart()
    assert CartPage(driver).get_item_prices() == [config.PRODUCT_PRICES[config.BACKPACK]]


def test_remove_one_product(inventory_page, driver):
    """TC-CART-004: removing one of two products leaves only the other one."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.add_to_cart(config.BIKE_LIGHT)
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.remove_item(config.BACKPACK)
    assert cart_page.get_item_names() == [config.BIKE_LIGHT]


def test_remove_all_products(inventory_page, driver):
    """TC-CART-005 (boundary: empty cart): removing every product empties the cart."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.add_to_cart(config.BIKE_LIGHT)
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.remove_item(config.BACKPACK)
    cart_page.remove_item(config.BIKE_LIGHT)
    assert cart_page.get_item_names() == []
    assert cart_page.get_cart_count() == 0


def test_continue_shopping(inventory_page, driver):
    """TC-CART-006: Continue Shopping returns to the inventory page."""
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.continue_shopping()
    assert cart_page.url_contains("inventory.html")


def test_proceed_to_checkout(inventory_page, driver):
    """TC-CART-007: Checkout opens the checkout information page."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.click_checkout()
    assert cart_page.url_contains("checkout-step-one.html")


def test_product_quantity_in_cart(inventory_page, driver):
    """TC-CART-008 (data validation): a product added once has quantity 1."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.open_cart()
    assert CartPage(driver).get_item_quantities() == ["1"]


def test_cart_kept_after_continue_shopping(inventory_page, driver):
    """TC-CART-009: the cart keeps its product after Continue Shopping."""
    inventory_page.add_to_cart(config.BACKPACK)
    inventory_page.open_cart()
    cart_page = CartPage(driver)
    cart_page.continue_shopping()
    assert cart_page.url_contains("inventory.html")
    inventory_page.get_title()
    assert inventory_page.get_cart_count() == 1
    inventory_page.open_cart()
    assert cart_page.url_contains("cart.html")
    assert cart_page.get_item_names() == [config.BACKPACK]
