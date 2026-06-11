"""
test_login.py — Login Page Tests (SauceDemo)
=============================================

These are PRODUCTION-QUALITY tests against https://www.saucedemo.com

Tests cover:
    - Valid login with standard user
    - Locked out user
    - Invalid credentials
    - Empty username/password

PATTERNS DEMONSTRATED:
    - Page Object Model usage
    - Playwright expect() assertions
    - Parameterized login scenarios
    - Marks (smoke, regression, ui)
    - Fixture usage (page, base_url)
"""

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
@pytest.mark.ui
class TestLogin:
    """Login functionality tests — smoke + regression."""

    def test_valid_login_standard_user(self, page, base_url):
        """
        SMOKE: Verify standard user can login successfully.

        Expected: User lands on inventory page with "Products" title.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login("standard_user", "secret_sauce")

        # Assert: should be on inventory page
        expect(page).to_have_url(f"{base_url}/inventory.html")
        inventory = InventoryPage(page)
        expect(inventory.title).to_have_text("Products")

    def test_locked_out_user(self, page, base_url):
        """
        Verify locked out user gets appropriate error message.

        Expected: Error message about locked out user.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login("locked_out_user", "secret_sauce")

        # Assert: error message should be displayed
        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text("locked out")

    def test_invalid_password(self, page, base_url):
        """
        Verify invalid password shows error.

        Expected: Error message about credentials.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login("standard_user", "wrong_password")

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text(
            "Username and password do not match"
        )


@pytest.mark.ui
@pytest.mark.regression
class TestLoginValidation:
    """Login field validation tests — regression suite."""

    def test_empty_username(self, page, base_url):
        """
        Verify empty username shows required field error.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login("", "secret_sauce")

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text("Username is required")

    def test_empty_password(self, page, base_url):
        """
        Verify empty password shows required field error.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login("standard_user", "")

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text("Password is required")

    def test_empty_credentials(self, page, base_url):
        """
        Verify both fields empty shows username required error.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login("", "")

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text("Username is required")

    @pytest.mark.parametrize("username,password,expected_error", [
        pytest.param("invalid_user", "secret_sauce",
                     "Username and password do not match",
                     id="invalid-username"),
        pytest.param("standard_user", "invalid_pass",
                     "Username and password do not match",
                     id="invalid-password"),
        pytest.param("", "secret_sauce",
                     "Username is required",
                     id="empty-username"),
        pytest.param("standard_user", "",
                     "Password is required",
                     id="empty-password"),
    ])
    def test_login_error_scenarios(self, page, base_url, username, password, expected_error):
        """
        DATA-DRIVEN: Multiple login failure scenarios from one test function.
        Each param set becomes its own test case in the report.
        """
        login_page = LoginPage(page)
        login_page.navigate(base_url)
        login_page.login(username, password)

        expect(login_page.error_message).to_be_visible()
        expect(login_page.error_message).to_contain_text(expected_error)
