"""
Tests > API > conftest.py — API test fixtures
===============================================

Provides API client fixtures scoped to API tests.
No browser needed — API tests are fast and lightweight.
"""

import pytest


@pytest.fixture
def users_api(api_client):
    """
    UsersAPI client — injected from root conftest.api_client.

    This thin wrapper exists so API tests can request 'users_api'
    as a readable fixture name.
    """
    return api_client
