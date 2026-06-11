"""
Topic 25-32: Day 4 Examples — Parallelization, Retries, Cross-Browser
=======================================================================
Run this file with specific PyTest plugin commands:

1. Parallel execution (xdist):
   pytest examples/topic_25_32_day4/ -n 2

2. Cross-Browser execution (Playwright):
   pytest examples/topic_25_32_day4/ --browser chromium --browser firefox

3. Retries (rerunfailures):
   pytest examples/topic_25_32_day4/ --reruns 2

4. HTML Report:
   pytest examples/topic_25_32_day4/ --html=reports/example_report.html --self-contained-html
"""

import pytest
import time
import random


# =============================================================================
# EXAMPLE 1: Parallel Execution (pytest-xdist)
# =============================================================================
# These tests take 2 seconds each.
# Running sequentially: ~6 seconds.
# Running `pytest -n 3`: ~2 seconds.

class TestParallelExecution:
    """Demonstrates that independent tests can run concurrently."""

    def test_independent_operation_1(self):
        time.sleep(2)
        assert True

    def test_independent_operation_2(self):
        time.sleep(2)
        assert True

    def test_independent_operation_3(self):
        time.sleep(2)
        assert True


# =============================================================================
# EXAMPLE 2: Retry Strategy for Flaky Tests
# =============================================================================
# Run with: pytest --reruns 3

class TestFlakinessManagement:
    """Demonstrates how retries handle unpredictable environments."""

    # Using a module-level variable to simulate a flaky service that passes on 2nd try
    attempts = 0

    @pytest.mark.flaky(reruns=2)
    def test_simulated_flaky_service(self):
        """
        This test fails on the first run, but passes on the second.
        The @pytest.mark.flaky decorator comes from pytest-rerunfailures.
        """
        TestFlakinessManagement.attempts += 1
        print(f"Attempt: {TestFlakinessManagement.attempts}")
        
        # In a real environment, you might hit a 502 Bad Gateway occasionally
        if TestFlakinessManagement.attempts < 2:
            assert False, "Simulated temporary network failure"
            
        assert True, "Passed on retry"


# =============================================================================
# EXAMPLE 3: Parameterizing Browsers (Cross-Browser)
# =============================================================================

class TestCrossBrowserLocal:
    """
    Demonstrates local cross-browser testing using PyTest parameterization.
    Note: In CI/CD, we prefer matrix jobs instead of this approach.
    """

    @pytest.mark.parametrize("browser_engine", ["chromium", "firefox", "webkit"])
    def test_browser_specific_behavior(self, playwright_instance, browser_engine):
        """
        We manually launch specific browsers here to demonstrate the engines.
        Normally, you'd use the `browser` fixture and CLI flags.
        """
        # Get the correct browser launcher (chromium, firefox, webkit)
        launcher = getattr(playwright_instance, browser_engine)
        
        # Launch browser with try-except to handle missing OS dependencies for WebKit
        try:
            browser = launcher.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate and verify it works on all engines
            page.goto("https://example.com")
            assert "Example Domain" in page.title()
            
            # Cleanup
            context.close()
            browser.close()
        except Exception as e:
            if "Host system is missing dependencies" in str(e):
                pytest.skip(f"Skipping {browser_engine} due to missing OS dependencies")
            else:
                raise e


# =============================================================================
# EXAMPLE 4: Debugging (Pause)
# =============================================================================

class TestDebugging:
    """Demonstrates the page.pause() debugger."""

    @pytest.mark.skip(reason="Skipped in CI so it doesn't freeze the pipeline")
    def test_debug_with_inspector(self, page):
        """
        Run this locally with headed mode to see the Playwright Inspector.
        `pytest --headed -k test_debug_with_inspector`
        """
        page.goto("https://www.saucedemo.com")
        
        # The test will freeze here and open the Inspector UI.
        # You can step through code and pick locators.
        page.pause()
        
        page.fill("[data-test='username']", "standard_user")
        page.fill("[data-test='password']", "secret_sauce")
        page.click("[data-test='login-button']")
        
        assert page.url == "https://www.saucedemo.com/inventory.html"
