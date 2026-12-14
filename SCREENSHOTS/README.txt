SCREENSHOTS - evidence folder
=============================

A) MANUAL SAUCEDEMO APPLICATION EVIDENCE
These 11 screenshots are manual captures of the real application in Brave. They support the stated application observations and are not from the final automated execution.

01_login_page.png              login page (TC-LOGIN-001)
02_locked_out_error.png        locked_out_user error message (TC-LOGIN-006)
03_inventory_page.png          Products page with six products (TC-PROD-001, 002)
04_sorted_and_cart_badge.png   sorted by price low to high; two items added (TC-PROD-005, 006, 010)
05_cart_with_items.png         cart with two items (TC-CART-001 to 003, 008)
06_checkout_info_page.png     Checkout: Your Information (TC-CART-007)
07_checkout_error.png         error 'First Name is required' (TC-CHK-005)
08_checkout_overview.png      item total 39.98, tax 3.20, total 43.18 (TC-OVR-001 to 004)
09_order_complete.png         order confirmation page (TC-ORD-001, 002)
10_access_denied.png          protected inventory after logout (TC-ORD-004, 005)
11_problem_user_inventory.png problem_user image observation (TC-PROD-015)

B) OFFICIAL 57-TEST REPORT
The report is TEST_REPORTS/test_report.html and SOURCE_CODE/SauceDemo_Automation_Project/reports/test_report.html. It records 57 passed, 0 failed, 0 skipped and was generated 14-Dec-2026 at 22:34:39 (00:10:09). The image 12_historical_51_test_report.png is the older 51-test report and is retained as history. A current report screenshot named 13_html_report_summary_57_tests.png is not yet present; capture it from the actual HTML report before submission. Do not use the historical image as the final result.

C) SUPPLEMENTARY FAILURE-SCREENSHOT VERIFICATION
This one-time check is separate from the official 57 tests. The supplementary report records one intentional assertion failure (00:00:18), and the matching automatically generated screenshot is present:

SCREENSHOTS/test_screenshot_demo_failure_call_pid18472_20261214_234349_347118_f50bf2c1.png
SOURCE_CODE/SauceDemo_Automation_Project/supplementary/screenshot_demo_report.html

The image shows the login page at the deliberate assertion. This is evidence that the hook saved a screenshot; it is not an application defect and is not counted in the official test results.
