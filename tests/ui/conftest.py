"""
Tests > UI > conftest.py — UI-specific fixtures
=================================================

These fixtures are ONLY available to tests in tests/ui/ and below.
They create isolated browser contexts and pages per test.

FIXTURE CHAIN:
    browser (from root) → context (here) → page (here)
    auth_state (from root) → authenticated_page (here)
"""

import pytest
import logging

from fixtures.browser_fixtures import create_context, create_page

logger = logging.getLogger(__name__)


@pytest.fixture
def context(browser):
    """
    Fresh browser context per test — complete isolation.
    New cookies, new localStorage, clean state.
    """
    ctx = create_context(browser)
    yield ctx
    ctx.close()


@pytest.fixture
def page(context):
    """
    Fresh page in an isolated context.
    This is the fixture most UI tests will request.
    """
    pg = create_page(context)
    yield pg
    pg.close()


@pytest.fixture
def authenticated_page(browser, auth_state):
    """
    Pre-authenticated page — skips login UI entirely.
    Uses storage state from the session-scoped auth_state fixture.

    Tests using this fixture start already logged in.
    """
    ctx = create_context(browser, storage_state=auth_state)
    pg = create_page(ctx)
    yield pg
    pg.close()
    ctx.close()
