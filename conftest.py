"""
Root conftest.py — The Master Fixture Hub (Day 3 Enhanced)
============================================================

WHAT CHANGED IN DAY 3:
    - Config loaded via AppConfig.load() (typed, validated)
    - Logging initialized via setup_logging()
    - Screenshot on failure via pytest_runtest_makereport hook
    - Trace capture on failure
    - API client fixture (session-scoped)
    - CLI options: --env, --headed
"""

import pytest
import logging
import os

from config.config import AppConfig
from utils.logger import setup_logging
from utils.screenshot_helper import capture_screenshot
from fixtures.browser_fixtures import create_playwright, create_browser
from fixtures.auth_fixtures import perform_login

logger = logging.getLogger(__name__)


# =============================================================================
# CLI OPTIONS
# =============================================================================

def pytest_addoption(parser):
    """Add custom CLI options for the framework."""
    parser.addoption(
        "--env", action="store", default="dev",
        help="Environment to run tests against (dev/staging/prod)"
    )


# =============================================================================
# SESSION-SCOPED FIXTURES
# =============================================================================

@pytest.fixture(scope="session")
def config(request):
    """
    Application config — session scoped, loaded once.
    Respects --env CLI option and environment variables.
    """
    env_name = request.config.getoption("--env")
    cfg = AppConfig.load(env_name)
    return cfg


@pytest.fixture(scope="session")
def base_url(config):
    """Base URL from config — used by all tests."""
    return config.base_url


@pytest.fixture(scope="session")
def api_base_url(config):
    """API base URL from config."""
    return config.api_base_url


@pytest.fixture(scope="session")
def playwright_instance():
    """Playwright instance — session scoped."""
    pw = create_playwright()
    yield pw
    logger.info("Stopping Playwright")
    pw.stop()


@pytest.fixture(scope="session")
def browser(playwright_instance, config):
    """Browser instance — session scoped, config-driven."""
    b = create_browser(
        playwright_instance,
        browser_name=config.browser,
        headless=config.headless
    )
    yield b
    logger.info("Closing browser")
    b.close()


@pytest.fixture(scope="session")
def auth_state(browser, config):
    """Authenticated storage state — login once, reuse everywhere."""
    return perform_login(
        browser,
        config.base_url,
        username=config.credentials.standard_user,
        password=config.credentials.password
    )


@pytest.fixture(scope="session")
def api_client(config):
    """
    API client — session scoped for connection pooling.
    Available to API tests via tests/api/conftest.py.
    """
    from api.users_api import UsersAPI
    client = UsersAPI(config.api_base_url)
    yield client
    client.close()


# =============================================================================
# HOOKS
# =============================================================================

def pytest_configure(config):
    """Called after CLI options parsed — initialize logging and directories."""
    setup_logging(log_level="INFO")
    for directory in ["reports", "logs", "screenshots", "traces"]:
        os.makedirs(directory, exist_ok=True)
    logger.info("PyTest session starting — framework configured")


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook: Capture screenshot and trace on test failure.

    hookwrapper=True lets us access the test outcome AFTER it runs.
    We only capture on 'call' phase failures (not setup/teardown).
    """
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        logger.error(f"❌ TEST FAILED: {item.nodeid}")

        # Try to get the page object from test fixtures
        page = None
        for fixture_name in ["page", "authenticated_page"]:
            if fixture_name in item.funcargs:
                page = item.funcargs[fixture_name]
                break

        if page:
            capture_screenshot(page, item.name)
