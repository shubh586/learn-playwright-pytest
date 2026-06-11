# Contributing to Playwright + PyTest Framework

Thank you for considering contributing to this project! This framework is designed as a learning resource and a production-ready template. Contributions that improve either aspect are welcome.

## How to Contribute

### 1. Reporting Issues

If you find a bug, have a question, or want to suggest an improvement:

- **Bug Reports**: Open an issue with a clear description, steps to reproduce, and expected vs actual behavior.
- **Questions**: Open a discussion or issue tagged with `question`.
- **Feature Requests**: Open an issue describing the feature and why it would be useful.

### 2. Submitting Changes

1. **Fork** the repository
2. **Create a branch** for your change:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** following the guidelines below
4. **Run the tests** to make sure nothing is broken:
   ```bash
   pytest tests/ -v
   ```
5. **Commit** with a clear message:
   ```bash
   git commit -m "Add: brief description of what you added"
   ```
6. **Push** and open a Pull Request

### 3. What to Contribute

**High-value contributions:**
- New theory notes for topics not covered
- Additional page objects for SauceDemo pages (checkout, item detail)
- New test scenarios that demonstrate different patterns
- Bug fixes in existing tests
- Documentation improvements
- Examples demonstrating advanced Playwright features

**Lower priority:**
- Adding new pip dependencies (keep the dependency surface small)
- Major architectural changes (open an issue first to discuss)

## Code Guidelines

### Test Files
- Test files must start with `test_` and live in `tests/`
- Use descriptive test names: `test_valid_login_standard_user`, not `test_1`
- Add docstrings explaining what each test verifies
- Use `@pytest.mark` decorators (`smoke`, `regression`, `ui`, `api`)

### Page Objects
- One class per page/component in `pages/`
- Inherit from `BasePage`
- Locators as instance attributes in `__init__`
- No assertions in page objects — assertions belong in tests

### Theory Notes
- Follow the existing structure: Overview, Problem Statement, Why This Exists, Industry Usage, Internal Working, Core Concepts, Best Practices, Summary
- Write in plain English — the target audience is learning
- Include production examples and anti-patterns

### Fixtures
- Complex fixture logic goes in `fixtures/` modules
- `conftest.py` imports and re-exports fixtures
- Use `yield` for fixtures that need teardown
- Document fixture scope and purpose with docstrings

## Development Setup

```bash
# Clone your fork
git clone https://github.com/<your-username>/playwright-pytest-framework.git
cd playwright-pytest-framework

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install browsers
playwright install --with-deps

# Verify everything works
pytest tests/ -v
```

## Test Naming Convention

```
tests/
├── api/           # API tests (no browser)
├── smoke/         # Critical path tests (run first)
└── ui/            # End-to-end browser tests
```

- **Smoke tests**: Verify the application is reachable and core flows work
- **UI tests**: Full end-to-end browser tests with Page Object Model
- **API tests**: REST API tests — fast, no browser needed

## Questions?

Open an issue and we'll help you out.
