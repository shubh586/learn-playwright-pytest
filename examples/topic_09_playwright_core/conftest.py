"""
Example conftest.py for Playwright examples
=============================================
Provides browser, context, and page fixtures for the example tests.
"""

import pytest
from fixtures.browser_fixtures import create_context, create_page


@pytest.fixture
def base_url():
    return "https://www.saucedemo.com"


@pytest.fixture
def context(browser):
    ctx = create_context(browser)
    yield ctx
    ctx.close()


@pytest.fixture
def page(context):
    pg = create_page(context)
    yield pg
    pg.close()
