"""
Topic 9-12: Playwright Core — Browser, Locators, Assertions, Waits
====================================================================
Run: pytest examples/topic_09_playwright_core/ -v
     (Requires: Chromium browser installed via `playwright install chromium`)

These examples run against SauceDemo and demonstrate:
    - Browser context isolation
    - Locator strategies (role, text, label, CSS, test-id)
    - Playwright expect() assertions with auto-retry
    - Auto-waiting behavior
"""

import pytest
from playwright.sync_api import expect


# =============================================================================
# EXAMPLE 1: Locator strategies ranked by preference
# =============================================================================

class TestLocatorStrategies:
    """Demonstrates all locator approaches from best to worst."""

    def test_get_by_role(self, page, base_url):
        """
        BEST: Role-based locators match accessibility semantics.
        They survive CSS refactors because roles don't change.
        """
        page.goto(base_url)
        login_button = page.get_by_role("button", name="Login")
        expect(login_button).to_be_visible()

    def test_get_by_placeholder(self, page, base_url):
        """
        GOOD: Placeholder text is user-visible and stable.
        """
        page.goto(base_url)
        username_field = page.get_by_placeholder("Username")
        username_field.fill("standard_user")
        assert username_field.input_value() == "standard_user"

    def test_get_by_text(self, page, base_url):
        """
        GOOD: Text-based locators match visible content.
        """
        page.goto(base_url)
        # Login to get to inventory page
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        # Find product by its visible text
        backpack = page.get_by_text("Sauce Labs Backpack")
        expect(backpack).to_be_visible()

    def test_locator_css(self, page, base_url):
        """
        OKAY: CSS selectors work but are fragile to CSS changes.
        Use data-test attributes for stability.
        """
        page.goto(base_url)
        username = page.locator("[data-test='username']")
        username.fill("test_user")
        assert username.input_value() == "test_user"

    def test_locator_chaining_and_filter(self, page, base_url):
        """
        ADVANCED: Chain locators and use filter for precise targeting.
        """
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        # Filter: find the specific product card containing "Backpack"
        product = page.locator("[data-test='inventory-item']").filter(
            has_text="Sauce Labs Backpack"
        )
        expect(product).to_be_visible()

        # Chain: get the price WITHIN that product card
        price = product.locator("[data-test='inventory-item-price']")
        expect(price).to_have_text("$29.99")


# =============================================================================
# EXAMPLE 2: Playwright assertions (auto-retrying)
# =============================================================================

class TestPlaywrightAssertions:
    """
    expect() assertions automatically retry until they pass or timeout.
    This is fundamentally different from PyTest's `assert`.
    """

    def test_page_title_assertion(self, page, base_url):
        """expect(page).to_have_title() waits for title to match."""
        page.goto(base_url)
        expect(page).to_have_title("Swag Labs")

    def test_url_assertion_after_navigation(self, page, base_url):
        """expect(page).to_have_url() waits for navigation to complete."""
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        # This auto-waits for the URL to change after login
        expect(page).to_have_url(f"{base_url}/inventory.html")

    def test_element_visibility_assertion(self, page, base_url):
        """expect(locator).to_be_visible() retries until visible."""
        page.goto(base_url)
        expect(page.locator("[data-test='login-button']")).to_be_visible()
        expect(page.locator("[data-test='error']")).not_to_be_visible()

    def test_text_content_assertion(self, page, base_url):
        """expect(locator).to_have_text() retries until text matches."""
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        expect(page.locator("[data-test='title']")).to_have_text("Products")

    def test_element_count_assertion(self, page, base_url):
        """expect(locator).to_have_count() verifies number of matches."""
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        # SauceDemo always has exactly 6 products
        expect(page.locator("[data-test='inventory-item']")).to_have_count(6)


# =============================================================================
# EXAMPLE 3: Auto-waiting demonstration
# =============================================================================

class TestAutoWaiting:
    """
    Playwright auto-waits on all actions. These tests demonstrate
    that NO explicit waits are needed for common interactions.
    """

    def test_click_auto_waits_for_visible(self, page, base_url):
        """
        click() automatically waits for the button to be:
        - Attached to DOM
        - Visible
        - Stable (not animating)
        - Enabled

        No sleep() or wait_for_selector() needed.
        """
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        # This click auto-waits for the button to be actionable
        page.locator("[data-test='login-button']").click()
        expect(page).to_have_url(f"{base_url}/inventory.html")

    def test_fill_auto_waits_for_editable(self, page, base_url):
        """
        fill() auto-waits for the input to be attached, visible,
        and editable before typing.
        """
        page.goto(base_url)
        # No wait needed — fill() handles it
        page.locator("[data-test='username']").fill("auto_wait_test")
        assert page.locator("[data-test='username']").input_value() == "auto_wait_test"


# =============================================================================
# EXAMPLE 4: Context isolation proof
# =============================================================================

class TestContextIsolation:
    """Proves that browser contexts provide complete isolation."""

    def test_login_does_not_leak_to_other_tests(self, page, base_url):
        """
        Login in this test should NOT affect the next test.
        Each test gets a fresh context with clean cookies.
        """
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()
        expect(page).to_have_url(f"{base_url}/inventory.html")

    def test_fresh_context_starts_logged_out(self, page, base_url):
        """
        This test gets a FRESH context — no cookies from previous test.
        Navigating to inventory should redirect to login.
        """
        page.goto(f"{base_url}/inventory.html")
        # Should be redirected to login page because we're not authenticated
        expect(page).to_have_url(base_url + "/")
