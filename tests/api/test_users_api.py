"""
test_users_api.py — API Tests against JSONPlaceholder
======================================================

Target: https://jsonplaceholder.typicode.com
These tests validate REST API endpoints using the UsersAPI client.

NO BROWSER NEEDED — these tests are 100x faster than UI tests.

PATTERNS DEMONSTRATED:
    - API client layer usage (UsersAPI)
    - Status code assertions
    - Response body validation
    - CRUD operations (Create, Read, Update, Delete)
    - Parameterized API test scenarios
    - Marks (@api, @smoke)
"""

import pytest


@pytest.mark.api
@pytest.mark.smoke
class TestUsersAPIRead:
    """Read operations — GET endpoints."""

    def test_list_users_returns_200(self, users_api):
        """Verify listing users returns 200 with data."""
        response = users_api.list_users()

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_get_single_user(self, users_api):
        """Verify getting a single user returns correct data structure."""
        response = users_api.get_user(2)

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 2
        assert "email" in data
        assert "name" in data
        assert "username" in data

    def test_get_nonexistent_user_returns_404(self, users_api):
        """Verify requesting a non-existent user returns 404."""
        response = users_api.get_user(999)

        assert response.status_code == 404

    @pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5, 6])
    def test_valid_user_ids(self, users_api, user_id):
        """Verify all valid user IDs return 200 with correct ID."""
        response = users_api.get_user(user_id)

        assert response.status_code == 200
        assert response.json()["id"] == user_id


@pytest.mark.api
class TestUsersAPIWrite:
    """Write operations — POST, PUT, PATCH, DELETE endpoints."""

    def test_create_user(self, users_api):
        """Verify creating a user returns 201 with created data."""
        response = users_api.create_user(
            name="Shubh Test",
            username="shubhtest",
            email="test@example.com"
        )

        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Shubh Test"
        assert data["username"] == "shubhtest"
        assert "id" in data

    def test_update_user_put(self, users_api):
        """Verify full update via PUT returns 200."""
        response = users_api.update_user(
            user_id=2,
            name="Updated Name",
            username="updateduser",
            email="updated@example.com"
        )

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Name"
        assert data["username"] == "updateduser"

    def test_partial_update_patch(self, users_api):
        """Verify partial update via PATCH returns 200."""
        response = users_api.patch_user(2, name="Patched Name")

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Patched Name"

    def test_delete_user(self, users_api):
        """Verify deleting a user returns 200 OK (JSONPlaceholder behavior)."""
        response = users_api.delete_user(2)

        assert response.status_code == 200


@pytest.mark.api
class TestUsersAPIResponseSchema:
    """Response schema validation — ensure API contract is stable."""

    def test_user_response_has_required_fields(self, users_api):
        """
        Verify the user object schema matches expected contract.
        This catches breaking API changes early.
        """
        response = users_api.get_user(1)
        user = response.json()

        required_fields = {"id", "email", "name", "username"}
        actual_fields = set(user.keys())

        assert required_fields.issubset(actual_fields), \
            f"Missing fields: {required_fields - actual_fields}"

    def test_email_format_is_valid(self, users_api):
        """Verify all user emails have valid format."""
        response = users_api.list_users()
        users = response.json()

        for user in users:
            assert "@" in user["email"], \
                f"Invalid email for user {user['id']}: {user['email']}"
            assert "." in user["email"].split("@")[1], \
                f"Invalid email domain for user {user['id']}: {user['email']}"
