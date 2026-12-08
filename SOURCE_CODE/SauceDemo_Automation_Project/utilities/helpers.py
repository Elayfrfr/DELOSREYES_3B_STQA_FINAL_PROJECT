import os
import time
import uuid
from datetime import datetime
from config import config


def price_to_number(price_text):
    """'$29.99' or 'Item total: $39.98' -> 29.99 or 39.98"""
    number_part = price_text.split("$")[1]
    return float(number_part)


def make_button_id(action, product_name):
    """('add-to-cart', 'Sauce Labs Backpack') -> 'add-to-cart-sauce-labs-backpack'"""
    return action + "-" + product_name.lower().replace(" ", "-")


def demo_pause():
    """pause only when --slow-mo is used"""
    if config.SLOW_MO:
        time.sleep(config.SLOW_MO_SECONDS)


def take_screenshot(driver, test_name):
    """save a screenshot and return its path, or None if it fails"""
    # keep only characters that are allowed in a file name
    safe_name = ""
    for character in test_name:
        if character.isalnum() or character in "-_":
            safe_name = safe_name + character
        else:
            safe_name = safe_name + "_"

    safe_name = safe_name[:80]

    # unique name: test name + process id + time + random part
    time_stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    random_part = uuid.uuid4().hex[:8]
    file_name = safe_name + "_pid" + str(os.getpid()) + "_" + time_stamp + "_" + random_part + ".png"

    try:
        os.makedirs(config.SCREENSHOT_DIR, exist_ok=True)
        file_path = os.path.join(config.SCREENSHOT_DIR, file_name)
        driver.save_screenshot(file_path)
        return file_path
    except Exception:
        # the browser may be closed; do not hide the real failure
        return None
