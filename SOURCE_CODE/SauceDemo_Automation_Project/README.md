# SauceDemo Automation Project

Automated tests for SauceDemo (https://www.saucedemo.com/) using Python, Selenium WebDriver, Pytest, pytest-html and the Page Object Model.
57 test cases cover 6 modules: Login, Inventory, Cart, Checkout Information, Checkout Overview, and Order Completion and Logout.

## Requirements
- Windows 10/11 (macOS and Linux also work)
- Python 3.x (tested with 3.14.7)
- Google Chrome (tested with 158.0.8127.88). Selenium 4 downloads the matching driver automatically.
- Internet access

## Installation (Windows, Visual Studio Code terminal)
Run these commands inside the `SauceDemo_Automation_Project` folder:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

If PowerShell blocks `activate`, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
The terminal shows `(.venv)` when the virtual environment is active. If `python` is not recognized, use `py` instead.

## Running the tests
| Goal | Command |
|---|---|
| All 57 tests (also creates the HTML report) | `python -m pytest` |
| One module (one file) | `python -m pytest tests/test_login.py` |
| One single test case | `python -m pytest -k TC-LOGIN-002` |
| Regression-tagged tests only | `python -m pytest -m regression` |
| Without a visible browser window | `python -m pytest --headless` |
| Firefox instead of Chrome | `python -m pytest --browser firefox` |
| Demonstration mode (slow) | `python -m pytest --slow-mo tests/test_login.py -v` |

### Normal mode and demonstration mode
- **Normal mode (default):** no fixed delays. The framework waits only as long as needed with `WebDriverWait` (explicit waits). The final 57-test run recorded in the HTML report took 00:10:09 (14-Dec-2026 22:34:39). The earlier 51-test run took 00:08:58.
- **Demonstration mode (`--slow-mo`):** adds a visible pause of 1 second (`SLOW_MO_SECONDS` in `config/config.py`) at selected actions so that an audience can follow. It is off unless `--slow-mo` is typed. The explicit waits are still used; the pauses are extra.

The pauses are made by `demo_pause()` in `utilities/helpers.py`, which does nothing in normal mode. They happen:
- after opening a URL, opening the cart and logging out (the menu is shown first);
- during login: after typing the username and password and after clicking Login;
- after adding or removing a product and after choosing a sort option;
- after Continue Shopping, Checkout, filling the checkout form, Continue, Cancel, Finish and Back Home;
- at the end of each test, so that the last page is visible before the browser closes.

Use `--slow-mo` with one file or one test, because 57 tests with pauses take a long time.

Note: every normal run replaces `reports/test_report.html` (set in `pytest.ini`).

## HTML report
Every `python -m pytest` run creates `reports/test_report.html` (set by `addopts` in `pytest.ini`).
Open it by double-clicking the file, or in the terminal: `start reports\test_report.html`.
It shows the number of passed, failed and skipped tests, the duration and the result of every test.

## Failure screenshots
When a test fails in setup or in the test body, a PNG is saved automatically:
- If the project is inside the submission folder, screenshots go to the top-level `SCREENSHOTS/` folder (two folders above this project: `.../SCREENSHOTS/`).
- If the project is used alone (for example cloned from GitHub), they go to `screenshots/` inside the project.
- File name: `<test name>_<phase>_pid<process id>_<date_time>_<8 random characters>.png`. The process id, timestamp and random suffix distinguish generated filenames.
- The feature can be checked with the separate one-time script `supplementary/screenshot_demo.py` (see below). It is not one of the test cases.
- A pytest warning is not a failure and does not create a screenshot. If the browser is already closed, no screenshot is saved and the original failure is still reported.

## How to read the results
- `PASSED`: the assertions were true. `FAILED`: an assertion was false or a wait timed out. `ERROR`: a problem in setup, for example the browser did not start. `SKIPPED`: not run.
- Pass rate = Passed / (Passed + Failed) x 100. Skipped tests are not counted.
- A failed test is not automatically an application bug. Repeat the steps manually first, then decide: script problem, special-account behaviour, or application defect.

## Screenshot check (supplementary, not part of the 57 tests)
`supplementary/screenshot_demo.py` fails once on purpose to check the automatic failure screenshot. It is outside the `tests` folder and is not collected by `python -m pytest`. Run it from the project folder with the virtual environment active:

    python -m pytest supplementary/screenshot_demo.py --html=supplementary/screenshot_demo_report.html

Verified separately on 14-Dec-2026: one intentional assertion failure (00:00:18) and a matching PNG in `SCREENSHOTS/`. See `supplementary/screenshot_demo_report.html`. This result is not part of the official 57-test report and is not an application defect. The `--html` option keeps the official `reports/test_report.html` unchanged.

## Folder structure
    SauceDemo_Automation_Project/
    |-- config/config.py          settings: URL, account, timeout, expected data
    |-- pages/                    Page Object Model classes
    |   |-- base_page.py  login_page.py  inventory_page.py
    |   |-- cart_page.py  checkout_page.py  overview_page.py
    |-- tests/                    57 test cases in 6 files
    |   |-- test_login.py  test_inventory.py  test_cart.py
    |   |-- test_checkout.py  test_order.py  test_logout.py
    |-- utilities/helpers.py      price_to_number, make_button_id, demo_pause, take_screenshot
    |-- supplementary/            screenshot_demo.py (one-time screenshot check, not a test case)
    |-- reports/                  HTML report (test_report.html)
    |-- conftest.py               fixtures, command-line options, screenshot hook
    |-- pytest.ini  requirements.txt  README.md

## Results
Final 57-test execution: 57 passed, 0 failed, 0 skipped; pass rate 100%; duration 00:10:09. HTML report generated 14-Dec-2026 at 22:34:39 (timezone not stated). The 51-test run dated 06-Dec-2026 is historical only.

## Known limitations
- Chrome only in the recorded runs. Firefox is supported (`--browser firefox`) but was not run.
- Boundary tests cover empty, 1-character and maximum-length input (TC-CHK-008) and special characters (TC-CHK-009).
- Special accounts: all four are tested for login; the product images of problem_user are compared with standard_user (TC-PROD-015). Other behaviour is not examined.
- Each test opens a new browser, which is reliable but slow.
- Failure screenshots are saved as files and are not embedded in the HTML report.
