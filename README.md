# STQA Final Project - SauceDemo Automation Framework

Course: IT-TESTQUA31 Testing and Quality Assurance
Student: Elisha C. De Los Reyes  |  BSIT 3B
GitHub repository: https://github.com/Elayfrfr/DELOSREYES_3B_STQA_FINAL_PROJECT

Project title: Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application

## Contents
| Folder | What is inside |
|---|---|
| SOURCE_CODE/SauceDemo_Automation_Project | The automation framework (Python, Selenium, Pytest, Page Object Model). Its README.md explains installation and commands. |
| DOCUMENTATION | Project description, SRS, test plan, user manual, technical documentation |
| TEST_CASES | Test scenarios and the 51 documented test cases with a traceability matrix |
| TEST_REPORTS | Test execution report, test summary report and test_report.html (official HTML report of the final 51-test run). Subfolder supplementary_verification: HTML report of the supplementary failure-screenshot check |
| BUG_REPORTS | Defect report (no confirmed defects) and defect template |
| SCREENSHOTS | 12 application evidence screenshots and the 5 automatic failure screenshots of the supplementary check (list in README.txt) |
| PRESENTATION | SauceDemo_STQA_Final_Project.pptx and the presentation outline |

## Quick start
    cd SOURCE_CODE\SauceDemo_Automation_Project
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python -m pytest                                        (all 51 tests, HTML report in reports\test_report.html)
    python -m pytest --slow-mo tests\test_login.py -v       (demonstration mode)

## Official results (final full run)
06-Dec-2026, 13:41: 51 collected, 51 passed, 0 failed, 0 skipped, 0 errors, pass rate 100%, 00:08:58.
Environment: Windows 11, Python 3.14.7, Pytest 9.2.0, Selenium 4.54.0, Google Chrome 158.0.8127.88.

## Supplementary verification (not part of the 51 test cases)
A temporary test file with deliberate failures was run once on 06-Dec-2026 to check the automatic failure screenshot (4 test-body failures, 1 setup failure, 1 passing control test). The file was deleted afterwards. Its screenshots are in SCREENSHOTS and its report is in TEST_REPORTS/supplementary_verification.
