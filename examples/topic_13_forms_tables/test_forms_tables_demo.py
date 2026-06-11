"""
Topic 13-14: Forms, Tables, Dropdowns — Examples
==================================================
Run: pytest examples/topic_13_forms_tables/ -v

Demonstrates form interactions, table handling, and dropdown selection
against SauceDemo.
"""

import pytest
from playwright.sync_api import expect


class TestFormInteractions:
    """Form input patterns against SauceDemo login."""

    def test_fill_clears_and_types(self, page, base_url):
        """
        fill() clears the field first, then sets the value.
        This is why it's preferred over type().
        """
        page.goto(base_url)
        username = page.locator("[data-test='username']")

        # First fill
        username.fill("first_value")
        assert username.input_value() == "first_value"

        # Second fill — automatically clears the first value
        username.fill("second_value")
        assert username.input_value() == "second_value"

    def test_clear_input_field(self, page, base_url):
        """Demonstrate clearing an input field."""
        page.goto(base_url)
        username = page.locator("[data-test='username']")

        username.fill("some_text")
        assert username.input_value() == "some_text"

        username.clear()
        assert username.input_value() == ""


class TestTableAndDropdown:
    """Table reading and dropdown interaction patterns."""

    def test_read_product_table(self, page, base_url):
        """
        Read product data from the inventory page.
        Products are displayed as cards (like a table).
        """
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        products = page.locator("[data-test='inventory-item']")
        count = products.count()
        assert count == 6

        # Read first product name and price
        first_product = products.nth(0)
        name = first_product.locator("[data-test='inventory-item-name']").text_content()
        price = first_product.locator("[data-test='inventory-item-price']").text_content()

        assert name is not None
        assert "$" in price

    def test_sort_dropdown_selection(self, page, base_url):
        """
        Demonstrate native <select> dropdown interaction.
        SauceDemo uses select_option() compatible dropdowns.
        """
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        sort_dropdown = page.locator("[data-test='product-sort-container']")

        # Sort by Price (low to high)
        sort_dropdown.select_option("lohi")

        # Verify first product is the cheapest
        first_price = page.locator("[data-test='inventory-item-price']").first
        expect(first_price).to_have_text("$7.99")

    def test_filter_product_by_text(self, page, base_url):
        """
        Use filter(has_text=...) to find specific product cards.
        This is the production pattern for interacting with list items.
        """
        page.goto(base_url)
        page.locator("[data-test='username']").fill("standard_user")
        page.locator("[data-test='password']").fill("secret_sauce")
        page.locator("[data-test='login-button']").click()

        # Find the Backpack product card specifically
        backpack = page.locator("[data-test='inventory-item']").filter(
            has_text="Sauce Labs Backpack"
        )
        expect(backpack).to_be_visible()

        # Get its price
        price = backpack.locator("[data-test='inventory-item-price']")
        expect(price).to_have_text("$29.99")

        # Add it to cart
        backpack.locator("button", has_text="Add to cart").click()
        expect(page.locator("[data-test='shopping-cart-badge']")).to_have_text("1")
