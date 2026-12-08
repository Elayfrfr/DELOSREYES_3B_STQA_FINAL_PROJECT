SCREENSHOTS - evidence folder
=============================

A) APPLICATION EVIDENCE SCREENSHOTS
   Manual captures of the real application https://www.saucedemo.com/ (Brave browser).

   01_login_page.png              login page (TC-LOGIN-001)
   02_locked_out_error.png        locked_out_user error message (TC-LOGIN-006)
   03_inventory_page.png          Products page with six products (TC-PROD-001, 002)
   04_sorted_and_cart_badge.png   sorted by price low to high, two items added, cart badge 2 (TC-PROD-005, 006, 010)
   05_cart_with_items.png         cart with two items, price and quantity (TC-CART-001 to 003, 008)
   06_checkout_info_page.png      Checkout: Your Information, empty form (TC-CART-007)
   07_checkout_error.png          error 'First Name is required' (TC-CHK-005)
   08_checkout_overview.png       overview: item total 39.98, tax 3.20, total 43.18 (TC-OVR-001 to 004)
   09_order_complete.png          'Thank you for your order!' page (TC-ORD-001, 002)
   10_access_denied.png           after logout, /inventory.html shows the login page with an error (TC-ORD-004, 005)
   11_problem_user_inventory.png  problem_user shows the same picture for every product (observation, not a defect)
   12_html_report_summary.png     reports/test_report.html of the final run: 51 passed

B) AUTOMATIC FAILURE SCREENSHOTS (supplementary evidence)
   Created by the framework (conftest.py hook and utilities/helpers.py) only when a test fails in setup
   or in the test body. Passed tests and pytest warnings create none.
   File name pattern: <test name>_<phase>_pid<process id>_<date_time>_<random>.png

   The main runs had no failing test, so they produced no failure screenshot. To verify the feature,
   a temporary test file with deliberately failing tests was run on 06-Dec-2026 (13:22) and then deleted.
   It produced these five files (4 test-body failures and 1 setup failure; the passing control test produced none):

   test_temp_setup_failure_setup_pid22484_20261206_132139_730348_9337d3a2.png
   test_temp_call_failure_1__call_pid22484_20261206_132151_976526_433aa8a9.png
   test_temp_call_failure_2__call_pid22484_20261206_132203_312677_69931aeb.png
   test_temp_call_failure_3__call_pid22484_20261206_132214_191439_90d8560f.png
   test_temp_call_failure_4__call_pid22484_20261206_132226_444920_5b1c5741.png

   The HTML report of that verification run is TEST_REPORTS/supplementary_verification/screenshot_verification_report.html.
   These failures were intentional, are not application defects, and are not part of the 51 test cases.
