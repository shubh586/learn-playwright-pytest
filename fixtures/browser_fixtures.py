"""
Browser Fixtures — Playwright browser, context, and page management
====================================================================

WHY THIS EXISTS:
    These fixtures manage the Playwright browser lifecycle.
    They implement the production pattern:
        browser (session) → context (function) → page (function)

    Browser fixtures are in a separate module (not conftest.py) to keep
    conftest lean. Conftest imports and re-exports these.

FIXTURE CHAIN:
    playwright_instance (session) → browser (session) → context (function) → page (function)

SCOPING RATIONALE:
    - session: playwright + browser — expensive to create (~3 seconds)
    - function: context + page — cheap to create (~50ms), needs isolation
"""

import logging
from playwright.sync_api import sync_playwright

logger = logging.getLogger(__name__)


def create_playwright():
    """
    Create and return a Playwright instance.
    Session-scoped — created once per test run.
    """
    logger.info("Starting Playwright")
    pw = sync_playwright().start()
    return pw


def create_browser(playwright_instance, browser_name="chromium", headless=True):
    """
    Launch a browser instance.
    Session-scoped — launched once, shared across all tests.

    Args:
        playwright_instance: Playwright instance
        browser_name: "chromium", "firefox", or "webkit"
        headless: True for CI, False for debugging
    """
    logger.info(f"Launching {browser_name} (headless={headless})")

    browser_type = getattr(playwright_instance, browser_name)
    browser = browser_type.launch(headless=headless)
    return browser


def create_context(browser, viewport=None, storage_state=None):
    """
    Create a new browser context.
    Function-scoped — new isolated context per test.

    Args:
        browser: Browser instance
        viewport: Viewport size dict (default: 1280x720)
        storage_state: Auth state dict/path for authenticated context
    """
    if viewport is None:
        viewport = {"width": 1280, "height": 720}

    context_options = {"viewport": viewport}

    if storage_state:
        context_options["storage_state"] = storage_state

    context = browser.new_context(**context_options)
    return context


def create_page(context):
    """
    Create a new page in the given context.
    Function-scoped — new page per test.
    """
    page = context.new_page()
    return page
