# 🎭 Production-Grade Playwright + PyTest Automation Project

A **complete, production-ready** test automation project built with Python, Playwright, and PyTest — designed as both a **learning curriculum** and a **real-world template**.

This repository was built as a **4-day structured training program** for automation engineers. Every file, every pattern, and every design decision is documented with theory notes explaining *why* it exists and *how* it's used in industry. You can follow the curriculum day by day, or use the project directly as a starting point for your own automation.

---

## 📚 The 4-Day Curriculum

This project was built incrementally across 4 days, each with 8 topics. The `docs/` folder contains **32 theory notes** — one per topic — covering everything from basic PyTest to CI/CD pipelines.

### Day 1 — PyTest Mastery & Foundation
*"Understand the engine before building the car"*

| # | Topic | Theory Note | What You'll Build |
|---|-------|-------------|-------------------|
| 1 | Project Structure | [`project_structure.txt`](docs/project_structure.txt) | Full directory scaffold |
| 2 | Test Discovery | [`test_discovery.txt`](docs/test_discovery.txt) | First test files with naming conventions |
| 3 | Assertions | [`assertions.txt`](docs/assertions.txt) | Assertion patterns in test files |
| 4 | Fixtures | [`fixtures.txt`](docs/fixtures.txt) | `conftest.py` with session/function fixtures |
| 5 | Fixture Scopes | [`fixture_scopes.txt`](docs/fixture_scopes.txt) | Scoped fixtures for browser, page, config |
| 6 | Conftest.py | [`conftest.txt`](docs/conftest.txt) | Multi-level conftest hierarchy |
| 7 | Parameterization | [`parameterization.txt`](docs/parameterization.txt) | Data-driven test patterns |
| 8 | Marks & Organization | [`marks_and_test_organization.txt`](docs/marks_and_test_organization.txt) | Smoke/regression markers, skip, xfail |

### Day 2 — Playwright Core & Browser Automation
*"Master the browser — locators, waits, and interactions"*

| # | Topic | Theory Note | What You'll Build |
|---|-------|-------------|-------------------|
| 9 | Browser Contexts | [`browser_contexts.txt`](docs/browser_contexts.txt) | Playwright fixtures in conftest |
| 10 | Locators | [`locators.txt`](docs/locators.txt) | Locator strategies in page objects |
| 11 | Playwright Assertions | [`playwright_assertions.txt`](docs/playwright_assertions.txt) | `expect()` patterns in tests |
| 12 | Waits & Dynamic Elements | [`waits_and_dynamic_elements.txt`](docs/waits_and_dynamic_elements.txt) | Auto-wait, explicit waits, timeout config |
| 13 | Forms & Inputs | [`forms_and_inputs.txt`](docs/forms_and_inputs.txt) | Form interaction patterns |
| 14 | Tables, Dropdowns, Uploads | [`tables_dropdowns_uploads.txt`](docs/tables_dropdowns_uploads.txt) | Complex UI interaction utilities |
| 15 | Page Object Model | [`page_object_model.txt`](docs/page_object_model.txt) | `pages/` with BasePage + derived POMs |
| 16 | Authentication | [`authentication.txt`](docs/authentication.txt) | Storage state, auth fixtures |

### Day 3 — Advanced Patterns & Framework Hardening
*"Production-grade patterns that separate junior from senior engineers"*

| # | Topic | Theory Note | What You'll Build |
|---|-------|-------------|-------------------|
| 17 | Config Management | [`config_management.txt`](docs/config_management.txt) | `config/` with env-based config loading |
| 18 | Environment Management | [`environment_management.txt`](docs/environment_management.txt) | `environments/` with dev/staging/prod |
| 19 | Logging | [`logging.txt`](docs/logging.txt) | Structured logging with rotation |
| 20 | Screenshots & Traces | [`screenshots_and_traces.txt`](docs/screenshots_and_traces.txt) | Auto-capture on failure, trace collection |
| 21 | API Testing | [`api_testing.txt`](docs/api_testing.txt) | `api/` directory with API client + tests |
| 22 | Network Interception | [`network_interception.txt`](docs/network_interception.txt) | Route mocking, request/response capture |
| 23 | Mocking | [`mocking.txt`](docs/mocking.txt) | `unittest.mock` patterns for isolation |
| 24 | Data-Driven Testing | [`data_driven_testing.txt`](docs/data_driven_testing.txt) | `test_data/` with JSON/CSV data loading |

### Day 4 — Scaling, CI/CD & Production Readiness
*"Ship it — make the project production-ready"*

| # | Topic | Theory Note | What You'll Build |
|---|-------|-------------|-------------------|
| 25 | Parallel Execution | [`parallel_execution.txt`](docs/parallel_execution.txt) | `pytest-xdist` config, worker isolation |
| 26 | Cross-Browser Testing | [`cross_browser_testing.txt`](docs/cross_browser_testing.txt) | Parameterized browser fixtures |
| 27 | Retry Strategy | [`retry_strategy.txt`](docs/retry_strategy.txt) | `pytest-rerunfailures`, flaky test handling |
| 28 | Reporting | [`reporting.txt`](docs/reporting.txt) | HTML reports, Allure integration |
| 29 | PyTest Plugins | [`pytest_plugins.txt`](docs/pytest_plugins.txt) | Key plugins, conftest as plugin |
| 30 | Debugging & Trace Viewer | [`debugging_traces.txt`](docs/debugging_traces.txt) | Debug workflow, headed mode, trace analysis |
| 31 | CI/CD Integration | [`cicd_integration.txt`](docs/cicd_integration.txt) | GitHub Actions workflow |
| 32 | Industry Concepts | [`industry_architecture.txt`](docs/industry_architecture.txt) | Test pyramid, smoke/regression strategy |

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/playwright-pytest-framework.git
cd playwright-pytest-framework

# 2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate       # Linux/macOS
# venv\Scripts\activate        # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install Playwright browsers
playwright install --with-deps

# 5. Run all tests
pytest tests/ -v
```

You should see **37 tests pass** against live applications (SauceDemo + JSONPlaceholder API).

---

## 📁 Project Structure

```text
playwright-pytest-framework/
├── api/                        # API client layer (wraps Python requests)
│   ├── base_api.py             # Base API class with logging & session management
│   └── users_api.py            # Users endpoint client
│
├── config/                     # Typed configuration models
│   └── config.py               # Pydantic-style AppConfig with env loading
│
├── docs/                       # 32 theory notes — one per curriculum topic
│
├── environments/               # Environment-specific JSON configs
│   ├── dev.json                # Default: SauceDemo + JSONPlaceholder
│   ├── staging.json
│   └── prod.json
│
├── examples/                   # 30+ isolated learning examples
│   ├── topic_01_project_structure/
│   ├── topic_02_test_discovery/
│   ├── ...
│   └── topic_25_32_day4/
│
├── fixtures/                   # Reusable PyTest fixtures
│   ├── browser_fixtures.py     # Playwright browser/context/page management
│   └── auth_fixtures.py        # Authentication & storage state
│
├── pages/                      # Page Object Model
│   ├── base_page.py            # Abstract base with common methods
│   ├── login_page.py           # SauceDemo login page
│   ├── inventory_page.py       # Products listing page
│   └── cart_page.py            # Shopping cart page
│
├── tests/                      # Production test suite
│   ├── api/                    # API tests (no browser needed)
│   │   └── test_users_api.py   # CRUD tests against JSONPlaceholder
│   ├── smoke/                  # Critical path smoke tests
│   │   └── test_health_check.py
│   └── ui/                     # End-to-end browser tests
│       ├── test_login.py       # Login page tests (7 scenarios)
│       └── test_inventory.py   # Products, sorting, cart (10 scenarios)
│
├── utils/                      # Utilities
│   ├── logger.py               # Structured logging setup
│   ├── config_reader.py        # Config file loading
│   ├── data_loader.py          # JSON/CSV test data loading
│   └── screenshot_helper.py    # Failure screenshot capture
│
├── .github/workflows/
│   └── playwright.yml          # CI/CD: cross-browser matrix, nightly cron
│
├── conftest.py                 # Root conftest — master fixture hub
├── pytest.ini                  # PyTest configuration & markers
├── requirements.txt            # Pinned Python dependencies
└── .gitignore
```

---

## 🏃 Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run in parallel (uses all CPU cores)
pytest tests/ -n auto

# Run only smoke tests
pytest tests/ -m smoke

# Run only API tests (no browser needed — very fast)
pytest tests/api/ -v

# Run only UI tests
pytest tests/ui/ -v

# Generate an HTML report
pytest tests/ --html=reports/report.html --self-contained-html

# Run with retries for flaky tests
pytest tests/ --reruns 2 --reruns-delay 1

# Run in headed mode (watch the browser)
pytest tests/ui/ --headed

# Run against a specific browser
pytest tests/ --browser firefox

# Run against a different environment
pytest tests/ --env staging
```

---

## 🧪 The `examples/` Sandbox

If you're learning, start here. The `examples/` directory contains **30+ isolated examples** teaching specific concepts without the complexity of the full project:

```bash
# Run Day 1 examples (PyTest fundamentals)
pytest examples/topic_01_project_structure/ -v
pytest examples/topic_04_fixtures/ -v

# Run Day 2 examples (Playwright)
pytest examples/topic_09_playwright_core/ -v

# Run Day 3 examples (Advanced patterns)
pytest examples/topic_17_config_logging/ -v
pytest examples/topic_21_api_testing/ -v
```

Each example folder maps to a curriculum topic and demonstrates the concept in isolation.

---

## 🛠️ Debugging Failures

When a test fails, the project automatically captures debugging artifacts:

| Artifact | Location | How to Use |
|----------|----------|------------|
| Structured logs | `logs/test_execution.log` | Read timestamped trail of actions |
| Screenshots | `screenshots/` | See the exact page state at failure |
| Traces | `traces/` | Time-travel debug with `playwright show-trace traces/<file>.zip` |

**Local debugging workflow:**
```bash
# Run a single failing test in headed mode
pytest tests/ui/test_login.py::TestLogin::test_valid_login -v --headed

# Use Playwright Inspector for interactive debugging
PWDEBUG=1 pytest tests/ui/test_login.py --headed
```

---

## ⚙️ Configuration

The project uses environment-based configuration. See `environments/dev.json` for the default config:

```json
{
    "base_url": "https://www.saucedemo.com",
    "api_base_url": "https://jsonplaceholder.typicode.com",
    "browser": "chromium",
    "headless": true,
    "timeout": 30000,
    "viewport": { "width": 1280, "height": 720 },
    "credentials": {
        "standard_user": "standard_user",
        "password": "secret_sauce"
    }
}
```

Override via CLI: `pytest --env staging` (uses `environments/staging.json`)

For sensitive values, create a `.env` file (see `.env.example`).

---

## 🏗️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.11+** | Language |
| **PyTest 9.x** | Test runner and fixture system |
| **Playwright 1.60** | Browser automation (Chromium, Firefox, WebKit) |
| **Requests** | API testing |
| **Pydantic** | Configuration validation |
| **pytest-xdist** | Parallel execution |
| **pytest-rerunfailures** | Flaky test retry |
| **pytest-html** | HTML reports |
| **allure-pytest** | Enterprise reporting |
| **GitHub Actions** | CI/CD pipeline |

---

## 🎯 Target Applications

| Application | Used For | URL |
|-------------|----------|-----|
| **SauceDemo** | UI tests (login, products, cart, checkout) | https://www.saucedemo.com |
| **JSONPlaceholder** | API tests (CRUD operations, schema validation) | https://jsonplaceholder.typicode.com |

Both are free, public testing applications used by the industry for automation training.

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on how to contribute to this project.

---

## 📖 Who Is This For?

- **QA Engineers** transitioning from manual to automation testing
- **Developers** who want to understand how production test frameworks work
- **SDETs** looking for a reference architecture with real patterns
- **Students** learning Playwright + PyTest from scratch
- **Teams** needing a starting template for their automation project

---

## 📋 Test Results

| Suite | Tests | Status |
|-------|-------|--------|
| API Tests (JSONPlaceholder) | 14 | ✅ All pass |
| Smoke Tests (Health Check) | 2 | ✅ All pass |
| UI Tests — Login (SauceDemo) | 11 | ✅ All pass |
| UI Tests — Inventory (SauceDemo) | 10 | ✅ All pass |
| **Total** | **37** | **✅ All Green** |
