"""
InventoryPage — Page Object for SauceDemo Products Page
========================================================

URL: https://www.saucedemo.com/inventory.html
Elements: Product list, sort dropdown, cart badge, header

DESIGN DECISIONS:
    1. Products are accessed via filter (by name) not by index — resilient
       to sort order changes
    2. Methods return self for chaining where appropriate
    3. get_product_names() returns a list for easy assertion in tests
    4. Cart badge handles the "not visible" case gracefully
"""

import logging
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class InventoryPage(BasePage):
    """Page object for the SauceDemo inventory/products page."""

    URL_PATH = "/inventory.html"

    def __init__(self, page):
        super().__init__(page)
        # Page-level locators
        self.title = page.locator("[data-test='title']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        self.burger_menu = page.get_by_role("button", name="Open Menu")

        # Product locators
        self.product_items = page.locator("[data-test='inventory-item']")

    def get_page_title_text(self):
        """Get the title text on the inventory page."""
        return self.title.text_content()

    def get_product_count(self):
        """Get the number of products displayed."""
        return self.product_items.count()

    def get_product_names(self):
        """Get all product names as a list."""
        names = []
        for i in range(self.product_items.count()):
            name = self.product_items.nth(i).locator(
                "[data-test='inventory-item-name']"
            ).text_content()
            names.append(name)
        return names

    def get_product_prices(self):
        """Get all product prices as a list of floats."""
        prices = []
        for i in range(self.product_items.count()):
            price_text = self.product_items.nth(i).locator(
                "[data-test='inventory-item-price']"
            ).text_content()
            prices.append(float(price_text.replace("$", "")))
        return prices

    def add_product_to_cart(self, product_name):
        """
        Add a product to cart by its name.

        Args:
            product_name: Exact product name (e.g., "Sauce Labs Backpack")
        """
        logger.info(f"Adding to cart: {product_name}")
        product = self.product_items.filter(has_text=product_name)
        product.locator("button", has_text="Add to cart").click()
        return self

    def remove_product_from_cart(self, product_name):
        """Remove a product from cart by its name."""
        logger.info(f"Removing from cart: {product_name}")
        product = self.product_items.filter(has_text=product_name)
        product.locator("button", has_text="Remove").click()
        return self

    def get_cart_count(self):
        """
        Get the number of items shown on the cart badge.

        Returns:
            int: Cart item count, or 0 if badge is not visible
        """
        if self.cart_badge.is_visible():
            return int(self.cart_badge.text_content())
        return 0

    def go_to_cart(self):
        """Click the cart icon to go to the cart page."""
        logger.info("Navigating to cart")
        self.cart_link.click()

    def sort_products(self, sort_option):
        """
        Sort products using the dropdown.

        Args:
            sort_option: One of 'az', 'za', 'lohi', 'hilo'
        """
        logger.info(f"Sorting products by: {sort_option}")
        self.sort_dropdown.select_option(sort_option)
        return self

    def open_menu(self):
        """Open the burger menu."""
        self.burger_menu.click()
        return self
