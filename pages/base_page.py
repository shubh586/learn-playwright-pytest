"""
BasePage — Abstract base class for all Page Objects
=====================================================

WHY THIS EXISTS:
    Every page in the application shares common functionality:
    - Navigation
    - Waiting for page load
    - Taking screenshots
    - Getting page title/URL

    Instead of duplicating these in every page object, we define them
    ONCE here. All page objects inherit from BasePage.

PRODUCTION PATTERN:
    BasePage provides the "contract" that all page objects follow.
    It holds the Playwright page reference and common utility methods.

RULE: BasePage should NOT contain assertions or test logic.
"""

import logging

logger = logging.getLogger(__name__)


class BasePage:
    """Abstract base class for all page objects."""

    def __init__(self, page):
        """
        Initialize with a Playwright Page instance.

        Args:
            page: Playwright Page object (injected via fixture)
        """
        self.page = page

    def navigate(self, path=""):
        """
        Navigate to a path relative to the current page's base URL.

        Args:
            path: URL path (e.g., "/inventory.html")
        """
        url = f"{self.page.url.split('/')[0]}//{self.page.url.split('/')[2]}{path}" if path else self.page.url
        logger.info(f"Navigating to: {path}")
        self.page.goto(path)

    def navigate_to_url(self, url):
        """Navigate to an absolute URL."""
        logger.info(f"Navigating to URL: {url}")
        self.page.goto(url)

    def get_title(self):
        """Get the current page title."""
        return self.page.title()

    def get_current_url(self):
        """Get the current page URL."""
        return self.page.url

    def take_screenshot(self, name="screenshot"):
        """
        Take a screenshot of the current page.

        Args:
            name: Screenshot filename (without extension)

        Returns:
            Path to the saved screenshot
        """
        path = f"screenshots/{name}.png"
        self.page.screenshot(path=path)
        logger.info(f"Screenshot saved: {path}")
        return path

    def wait_for_page_load(self):
        """Wait for the page to fully load (network idle)."""
        self.page.wait_for_load_state("networkidle")

    def is_element_visible(self, locator):
        """
        Check if an element is visible on the page.

        Args:
            locator: Playwright Locator object

        Returns:
            bool: True if visible
        """
        return locator.is_visible()

    def scroll_to_bottom(self):
        """Scroll to the bottom of the page."""
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    def scroll_to_element(self, locator):
        """Scroll until element is in viewport."""
        locator.scroll_into_view_if_needed()
