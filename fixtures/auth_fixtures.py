"""
Auth Fixtures — Authentication state management
=================================================

WHY THIS EXISTS:
    Login is expensive (2-5 seconds) and fragile (depends on login UI).
    Auth fixtures login ONCE per session and save the storage state.
    Every test gets a pre-authenticated context instantly.

PATTERN:
    auth_state (session) → authenticated_context (function) → authenticated_page (function)
"""

import logging

logger = logging.getLogger(__name__)


def perform_login(browser, base_url, username, password):
    """
    Perform login and return the storage state.

    This runs ONCE per session. The returned state is injected into
    every test's browser context.

    Args:
        browser: Browser instance
        base_url: Application base URL
        username: Login username
        password: Login password

    Returns:
        dict: Storage state containing cookies and localStorage
    """
    logger.info(f"Performing login as '{username}' to save auth state")
    context = browser.new_context()
    page = context.new_page()

    page.goto(base_url)
    page.locator("[data-test='username']").fill(username)
    page.locator("[data-test='password']").fill(password)
    page.locator("[data-test='login-button']").click()

    # Wait for login to complete — we should land on inventory page
    page.wait_for_url("**/inventory.html")
    logger.info("Login successful — saving storage state")

    # Capture the authenticated state
    state = context.storage_state()
    context.close()
    return state
