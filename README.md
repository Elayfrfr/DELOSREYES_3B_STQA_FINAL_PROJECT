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
| TEST_CASES | Test scenarios (Word) and the 57 documented test cases (Excel workbook with a traceability sheet) |
| TEST_REPORTS | Test execution report, test summary report and the final test_report.html (57 passed, 0 failed, 0 skipped). Subfolder previous_51_test_run contains historical HTML evidence only |
| BUG_REPORTS | Defect report workbook (Excel): no confirmed defects recorded, defect template |
| SCREENSHOTS | 11 manual application screenshots, one historical 51-test report image, and the verified supplementary failure screenshot; latest official 57-test report screenshot still requires manual capture (see SCREENSHOTS/README.txt) |
| PRESENTATION | SauceDemo_STQA_Final_Project.pptx and the presentation outline |

## Quick start
    cd SOURCE_CODE\SauceDemo_Automation_Project
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python -m pytest                                        (all 57 tests, HTML report in reports\test_report.html)
    python -m pytest --slow-mo tests\test_login.py -v       (demonstration mode)

## Official results
Final 57-test execution (HTML report generated 14-Dec-2026 at 22:34:39; timezone not stated): 57 collected, 57 passed, 0 failed, 0 skipped, 0 errors, pass rate 100%, duration 00:10:09. Environment recorded in the report: Windows 11, Python 3.14.7 and Pytest 9.2.0. The framework uses Selenium and Google Chrome; exact versions are not recorded in the final HTML report. See TEST_REPORTS/test_report.html. The 51-test report dated 06-Dec-2026 is historical only.

## Supplementary verification (not part of the 57 test cases)
The separate one-time script supplementary/screenshot_demo.py produced one intentional assertion failure (00:00:18). Its verification report and matching screenshot are included. This is supplementary evidence, not part of the official 57-test results and not an application defect.
