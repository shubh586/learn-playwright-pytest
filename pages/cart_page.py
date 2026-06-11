"""
CartPage — Page Object for SauceDemo Cart Page
================================================

URL: https://www.saucedemo.com/cart.html
"""

import logging
from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class CartPage(BasePage):
    """Page object for the SauceDemo shopping cart page."""

    def __init__(self, page):
        super().__init__(page)
        self.title = page.locator("[data-test='title']")
        self.cart_items = page.locator("[data-test='inventory-item']")
        self.checkout_button = page.locator("[data-test='checkout']")
        self.continue_shopping = page.locator("[data-test='continue-shopping']")

    def get_cart_item_names(self):
        """Get names of all items in the cart."""
        names = []
        for i in range(self.cart_items.count()):
            name = self.cart_items.nth(i).locator(
                "[data-test='inventory-item-name']"
            ).text_content()
            names.append(name)
        return names

    def get_cart_item_count(self):
        """Get number of items in cart."""
        return self.cart_items.count()

    def remove_item(self, item_name):
        """Remove an item from cart by name."""
        logger.info(f"Removing from cart: {item_name}")
        item = self.cart_items.filter(has_text=item_name)
        item.locator("button", has_text="Remove").click()
        return self

    def proceed_to_checkout(self):
        """Click the checkout button."""
        logger.info("Proceeding to checkout")
        self.checkout_button.click()

    def continue_shopping_click(self):
        """Go back to products."""
        self.continue_shopping.click()
