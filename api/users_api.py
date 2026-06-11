"""
UsersAPI — API client for JSONPlaceholder Users endpoints
=========================================================

Target: https://jsonplaceholder.typicode.com
Endpoints:
    GET    /users          → List users
    GET    /users/{id}     → Get single user
    POST   /users          → Create user
    PUT    /users/{id}     → Update user (full)
    PATCH  /users/{id}     → Update user (partial)
    DELETE /users/{id}     → Delete user

DESIGN:
    Each method returns the raw response object.
    Tests own the assertions — API client only makes calls.
"""

import logging
from api.base_api import BaseAPI

logger = logging.getLogger(__name__)


class UsersAPI(BaseAPI):
    """API client for /users endpoints on JSONPlaceholder."""

    def list_users(self):
        """
        Get list of users.

        Returns:
            Response with a list of user objects.
        """
        return self.get("/users")

    def get_user(self, user_id):
        """
        Get a single user by ID.

        Args:
            user_id: User ID (1-10 exist on JSONPlaceholder)

        Returns:
            Response with a user object.
        """
        return self.get(f"/users/{user_id}")

    def create_user(self, name, username, email):
        """
        Create a new user.

        Args:
            name: User's name
            username: User's username
            email: User's email

        Returns:
            Response with created object and ID.
        """
        return self.post("/users", json={"name": name, "username": username, "email": email})

    def update_user(self, user_id, name, username, email):
        """
        Update a user (full replacement).

        Args:
            user_id: User ID to update
            name: New name
            username: New username
            email: New email
        """
        return self.put(f"/users/{user_id}", json={"name": name, "username": username, "email": email})

    def patch_user(self, user_id, **fields):
        """
        Partially update a user.

        Args:
            user_id: User ID to update
            **fields: Fields to update (e.g., name="New Name")
        """
        return self.patch(f"/users/{user_id}", json=fields)

    def delete_user(self, user_id):
        """
        Delete a user.

        Args:
            user_id: User ID to delete

        Returns:
            Response (200 on success for JSONPlaceholder)
        """
        return self.delete(f"/users/{user_id}")
