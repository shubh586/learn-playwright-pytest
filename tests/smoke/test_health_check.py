"""
test_health_check.py — Smoke Health Check Tests
=================================================

These are the FIRST tests that run in any CI pipeline.
They verify that the application is reachable and responding.

If these fail, nothing else should run.
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_application_is_reachable(page, base_url):
    """
    HEALTH CHECK: Verify the application loads.
    This is the most critical smoke test.
    """
    page.goto(base_url)
    expect(page).to_have_title("Swag Labs")


@pytest.mark.smoke
def test_login_page_elements_present(page, base_url):
    """
    HEALTH CHECK: Verify core login page elements are present.
    If these are missing, the application is broken.
    """
    page.goto(base_url)

    # Core elements should be visible
    expect(page.locator("[data-test='username']")).to_be_visible()
    expect(page.locator("[data-test='password']")).to_be_visible()
    expect(page.locator("[data-test='login-button']")).to_be_visible()
