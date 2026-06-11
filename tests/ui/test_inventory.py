"""
test_inventory.py — Inventory/Products Page Tests (SauceDemo)
==============================================================

These tests use the authenticated_page fixture — they skip login entirely
by injecting pre-saved storage state. This makes them:
    - Faster (no login overhead)
    - More focused (testing inventory, not login)
    - More reliable (login failures don't cascade)

PATTERNS DEMONSTRATED:
    - Storage state auth (via authenticated_page fixture)
    - Page Object Model for complex page interactions
    - Sorting verification
    - Cart operations
    - Playwright assertions for dynamic content
"""

import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


@pytest.mark.smoke
@pytest.mark.ui
class TestInventory:
    """Core inventory page functionality — smoke tests."""

    def test_products_page_loads(self, authenticated_page, base_url):
        """
        SMOKE: Verify the products page loads with correct title.
        """
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        expect(inventory.title).to_have_text("Products")

    def test_six_products_displayed(self, authenticated_page, base_url):
        """
        SMOKE: Verify all 6 products are displayed.
        SauceDemo always has exactly 6 products.
        """
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        assert inventory.get_product_count() == 6

    def test_add_product_to_cart(self, authenticated_page, base_url):
        """
        SMOKE: Verify adding a product updates the cart badge.
        """
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.add_product_to_cart("Sauce Labs Backpack")

        # Cart badge should show "1"
        expect(inventory.cart_badge).to_have_text("1")


@pytest.mark.ui
@pytest.mark.regression
class TestInventorySorting:
    """Product sorting tests — regression suite."""

    def test_sort_by_name_a_to_z(self, authenticated_page, base_url):
        """Verify sorting by Name (A to Z)."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.sort_products("az")
        names = inventory.get_product_names()

        assert names == sorted(names), f"Products not sorted A-Z: {names}"

    def test_sort_by_name_z_to_a(self, authenticated_page, base_url):
        """Verify sorting by Name (Z to A)."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.sort_products("za")
        names = inventory.get_product_names()

        assert names == sorted(names, reverse=True), \
            f"Products not sorted Z-A: {names}"

    def test_sort_by_price_low_to_high(self, authenticated_page, base_url):
        """Verify sorting by Price (low to high)."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.sort_products("lohi")
        prices = inventory.get_product_prices()

        assert prices == sorted(prices), \
            f"Prices not sorted low to high: {prices}"

    def test_sort_by_price_high_to_low(self, authenticated_page, base_url):
        """Verify sorting by Price (high to low)."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.sort_products("hilo")
        prices = inventory.get_product_prices()

        assert prices == sorted(prices, reverse=True), \
            f"Prices not sorted high to low: {prices}"


@pytest.mark.ui
@pytest.mark.regression
class TestCartOperations:
    """Shopping cart operations — regression suite."""

    def test_add_multiple_products(self, authenticated_page, base_url):
        """Verify adding multiple products updates cart badge correctly."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.add_product_to_cart("Sauce Labs Backpack")
        inventory.add_product_to_cart("Sauce Labs Bike Light")

        expect(inventory.cart_badge).to_have_text("2")

    def test_remove_product_from_cart(self, authenticated_page, base_url):
        """Verify removing a product updates cart badge."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.add_product_to_cart("Sauce Labs Backpack")
        expect(inventory.cart_badge).to_have_text("1")

        inventory.remove_product_from_cart("Sauce Labs Backpack")
        # Badge should disappear when cart is empty
        expect(inventory.cart_badge).not_to_be_visible()

    def test_cart_shows_added_products(self, authenticated_page, base_url):
        """Verify cart page shows the correct products."""
        authenticated_page.goto(f"{base_url}/inventory.html")
        inventory = InventoryPage(authenticated_page)

        inventory.add_product_to_cart("Sauce Labs Backpack")
        inventory.add_product_to_cart("Sauce Labs Fleece Jacket")
        inventory.go_to_cart()

        cart = CartPage(authenticated_page)
        item_names = cart.get_cart_item_names()

        assert "Sauce Labs Backpack" in item_names
        assert "Sauce Labs Fleece Jacket" in item_names
        assert cart.get_cart_item_count() == 2
