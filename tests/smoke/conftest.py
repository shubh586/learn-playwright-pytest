"""
Tests > Smoke > conftest.py — Smoke test fixtures
===================================================
Smoke tests get their own context and page since they might
run independently of the full UI suite.
"""

import pytest
from fixtures.browser_fixtures import create_context, create_page


@pytest.fixture
def context(browser):
    """Fresh context for smoke tests."""
    ctx = create_context(browser)
    yield ctx
    ctx.close()


@pytest.fixture
def page(context):
    """Fresh page for smoke tests."""
    pg = create_page(context)
    yield pg
    pg.close()
