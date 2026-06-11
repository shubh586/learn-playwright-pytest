"""
Topic 21-22: API Testing & Network Interception — Examples
===========================================================
Run: pytest examples/topic_21_api_testing/ -v
"""

import pytest
import json
from api.users_api import UsersAPI
from api.base_api import BaseAPI


# =============================================================================
# EXAMPLE 1: API client usage
# =============================================================================

class TestAPIClientExamples:
    """Demonstrates the API client layer pattern."""

    @pytest.fixture
    def api(self):
        """Create a UsersAPI client for examples."""
        client = UsersAPI("https://jsonplaceholder.typicode.com")
        yield client
        client.close()

    def test_get_user_and_validate_schema(self, api):
        """
        Production pattern: validate response schema, not just status.
        Schema validation catches breaking API changes early.
        """
        response = api.get_user(1)

        assert response.status_code == 200

        user = response.json()
        # Validate schema — these fields must exist
        assert isinstance(user["id"], int)
        assert isinstance(user["email"], str)
        assert "@" in user["email"]
        assert isinstance(user["name"], str)
        assert isinstance(user["username"], str)

    def test_create_user_returns_id(self, api):
        """Verify POST returns created resource with ID."""
        response = api.create_user(name="Test User", username="testuser", email="test@test.com")

        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["name"] == "Test User"

    def test_delete_returns_success(self, api):
        """Verify DELETE returns 200 OK (JSONPlaceholder behavior)."""
        response = api.delete_user(2)
        assert response.status_code == 200

    def test_not_found_returns_404(self, api):
        """Verify non-existent resource returns 404."""
        response = api.get_user(9999)
        assert response.status_code == 404


# =============================================================================
# EXAMPLE 2: API for test data setup
# =============================================================================

class TestAPIAsSetup:
    """
    Use API to set up test data instead of UI.
    This is 100x faster than clicking through forms.
    """

    @pytest.fixture
    def api(self):
        client = UsersAPI("https://jsonplaceholder.typicode.com")
        yield client
        client.close()

    def test_create_then_verify(self, api):
        """
        Pattern: API creates data, then API verifies it.
        In real projects, you'd create via API, then verify via UI.
        """
        # SETUP: Create user via API
        create_response = api.create_user(name="Setup User", username="setup", email="test@test.com")
        assert create_response.status_code == 201

        # JSONPlaceholder doesn't actually persist, but it returns an ID
        created_id = create_response.json()["id"]
        assert created_id is not None


# =============================================================================
# EXAMPLE 3: Parameterized API testing
# =============================================================================

class TestParameterizedAPI:
    """Data-driven API testing with parametrize."""

    @pytest.fixture
    def api(self):
        client = UsersAPI("https://jsonplaceholder.typicode.com")
        yield client
        client.close()

    @pytest.mark.parametrize("user_id,expected_status", [
        pytest.param(1, 200, id="user-1-exists"),
        pytest.param(2, 200, id="user-2-exists"),
        pytest.param(999, 404, id="user-999-not-found"),
        pytest.param(0, 404, id="user-0-not-found"),
    ])
    def test_user_existence(self, api, user_id, expected_status):
        """One test function covers all user existence scenarios."""
        response = api.get_user(user_id)
        assert response.status_code == expected_status
