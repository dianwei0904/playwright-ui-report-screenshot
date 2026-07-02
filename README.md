# Playwright UI Report Screenshot

This is a UI automation testing project built with **Playwright**, **pytest**, and **pytest-html**.

The project demonstrates how to automate browser testing, validate test results with assertions, generate an HTML test report, and save screenshots as visual test evidence.

## Project Purpose

The purpose of this project is to demonstrate a complete basic UI automation workflow.

This project covers:

- Browser automation with Playwright
- Test execution with pytest
- UI validation with assertions
- HTML report generation
- Screenshot evidence after test execution
- GitHub-ready QA automation project structure

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Programming language |
| pytest | Test execution framework |
| Playwright | Browser automation tool |
| pytest-html | HTML test report generation |
| uv | Python package and virtual environment management |

## Test Target

This project uses the public demo website:

```text
https://www.saucedemo.com/
```

The website is used for practicing login-related UI automation scenarios.

## Test Scenarios

| Test Case | Description | Expected Result |
|---|---|---|
| Valid Login | Login with a valid username and password | User should be redirected to the inventory page and see the Products title |
| Invalid Login | Login with an invalid username and password | Error message should be displayed |

## Project Structure

```text
playwright-ui-report-screenshot/
├── tests/
│   └── test_login.py
├── screenshots/
├── reports/
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

## Setup

Create a virtual environment:

```bash
uv venv
source .venv/bin/activate
```

Install dependencies:

```bash
uv pip install -r requirements.txt
playwright install
```

## Run Tests

Run the test suite:

```bash
python -m pytest
```

## Test Report

After running the tests, an HTML report will be generated at:

```text
reports/report.html
```

Open the report on macOS:

```bash
open reports/report.html
```

## Screenshots

Screenshots are saved under:

```text
screenshots/
```

Example screenshot files:

```text
valid_login_success_xxxxx.png
invalid_login_error_xxxxx.png
```

These screenshots provide visual evidence for the UI test execution result.

## How Test Results Are Verified

This project does not rely on manual observation to determine whether a test passes or fails.

The test result is verified by Playwright assertions.

Example assertions:

```python
expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
expect(page.locator(".title")).to_have_text("Products")
expect(error_message).to_be_visible()
expect(error_message).to_contain_text("Username and password do not match")
```

If any assertion fails, pytest will mark the test case as failed.

## Test Result Example

```text
tests/test_login.py::test_valid_login PASSED
tests/test_login.py::test_invalid_login PASSED

2 passed
```

## Generated Files

This project generates the following execution artifacts:

```text
reports/report.html
screenshots/*.png
```

These files are excluded from Git tracking by `.gitignore` because they are generated every time the tests run.

## Notes

The generated report and screenshots are not committed to Git by default.

If selected screenshots are needed for GitHub display, they can be copied into a separate folder such as:

```text
docs/
```

## Author

QA Automation Portfolio Project