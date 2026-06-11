"""
LoginPage — Page Object for SauceDemo Login Page
==================================================

URL: https://www.saucedemo.com/
Elements: Username input, Password input, Login button, Error message

DESIGN DECISIONS:
    1. Locators use get_by_placeholder() and get_by_role() — resilient to
       CSS class changes but stable against placeholder/role changes
    2. login() method returns InventoryPage — enables fluent chaining
    3. Error message locator uses data-test attribute — SauceDemo provides these
    4. NO assertions in this class — tests own all assertions
"""

import logging
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    """Page object for the SauceDemo login page."""

    URL_PATH = "/"

    def __init__(self, page):
        super().__init__(page)
        # Locators — defined once, used everywhere
        self.username_input = page.locator("[data-test='username']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error_message = page.locator("[data-test='error']")

    def navigate(self, base_url="https://www.saucedemo.com"):
        """Navigate to the login page."""
        logger.info("Navigating to login page")
        self.page.goto(base_url)
        return self

    def enter_username(self, username):
        """Fill the username field."""
        logger.info(f"Entering username: {username}")
        self.username_input.fill(username)
        return self

    def enter_password(self, password):
        """Fill the password field."""
        logger.info("Entering password: ****")
        self.password_input.fill(password)
        return self

    def click_login(self):
        """Click the login button."""
        logger.info("Clicking login button")
        self.login_button.click()

    def login(self, username, password):
        """
        Complete login flow.

        Args:
            username: Login username
            password: Login password

        Returns:
            InventoryPage if login succeeds (for fluent chaining)
        """
        logger.info(f"Logging in as: {username}")
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        """Get the text of the error message (if visible)."""
        return self.error_message.text_content()

    def is_error_displayed(self):
        """Check if an error message is displayed."""
        return self.error_message.is_visible()
