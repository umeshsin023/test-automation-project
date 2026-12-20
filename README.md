# Test Automation Framework

![CI](https://github.com/YOUR-USERNAME/test-automation-project/actions/workflows/ci.yml/badge.svg)

Automated UI and API tests written in Python, run automatically by GitHub Actions on every push and pull request.

## What it tests

| Layer | Target | What is covered |
|-------|--------|-----------------|
| UI | [saucedemo.com](https://www.saucedemo.com) | Login (valid, invalid, locked-out, empty fields), logout, add/remove items, cart contents |
| API | [restful-booker](https://restful-booker.herokuapp.com) | Create, read, update and delete bookings, auth token, 403 and 404 handling |

## Tools

- **Python 3.10+** and **pytest** as the test runner
- **Selenium 4** for browser automation (Chrome, driver managed automatically)
- **requests** for API calls
- **pytest-html** for HTML reports, with a screenshot attached to every failed UI test
- **GitHub Actions** for CI

## Design

- **Page Object pattern**: each page has a class in `pages/` that holds its locators and actions. Tests never touch raw locators, so a UI change means editing one file.
- **Fixtures** in `conftest.py` handle browser setup, login, API client, auth token and booking clean-up.
- **Config** in `utils/config.py`, overridable with environment variables.

## Project structure

```
test-automation-project/
├── pages/            # Page Object classes
├── tests/
│   ├── ui/           # Selenium UI tests
│   └── api/          # requests API tests
├── utils/            # config and API client
├── conftest.py       # fixtures and screenshot-on-failure hook
├── pytest.ini        # pytest settings and markers
├── requirements.txt
└── .github/workflows/ci.yml
```

## Setup

Requires Python 3.10+ and Google Chrome.

```bash
git clone https://github.com/YOUR-USERNAME/test-automation-project.git
cd test-automation-project
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

## Running the tests

```bash
pytest                          # everything
pytest -m api                   # API tests only
pytest -m ui                    # UI tests only
HEADLESS=false pytest -m ui     # watch the browser (Windows PowerShell: $env:HEADLESS="false"; pytest -m ui)
```

An HTML report is written to `reports/report.html`. Failed UI tests include a screenshot.

## CI/CD

`.github/workflows/ci.yml` installs dependencies, runs the API and UI tests, and uploads the reports as a build artifact. The badge at the top shows the latest status.

## Report screenshot

_Add a screenshot of `reports/report.html` here after your first run._
