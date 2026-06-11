"""
BaseAPI — Abstract base class for API clients
================================================

WHY THIS EXISTS:
    Wraps the requests library with:
    - Automatic base URL prepending
    - Request/response logging
    - Session management (connection pooling)
    - Common headers and auth

    Concrete API classes (UsersAPI, AuthAPI) inherit from this.

PATTERN:
    Similar to BasePage for UI — one base, many concrete implementations.
"""

import logging
import requests

logger = logging.getLogger(__name__)


class BaseAPI:
    """Base class for all API client classes."""

    def __init__(self, base_url, headers=None):
        """
        Initialize the API client.

        Args:
            base_url: API base URL (e.g., "https://reqres.in/api")
            headers: Default headers for all requests
        """
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

        # Default headers
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })
        if headers:
            self.session.headers.update(headers)

    def _log_request(self, method, url, **kwargs):
        """Log outgoing request."""
        logger.info(f"API {method} → {url}")
        if "json" in kwargs:
            logger.debug(f"  Request body: {kwargs['json']}")
        if "params" in kwargs:
            logger.debug(f"  Query params: {kwargs['params']}")

    def _log_response(self, response):
        """Log incoming response."""
        logger.info(f"API ← {response.status_code} ({response.elapsed.total_seconds():.2f}s)")
        if response.status_code >= 400:
            logger.warning(f"  Response body: {response.text[:500]}")

    def get(self, endpoint, **kwargs):
        """
        Send GET request.

        Args:
            endpoint: API path (e.g., "/users/1")
            **kwargs: Passed to requests.get()

        Returns:
            requests.Response
        """
        url = f"{self.base_url}{endpoint}"
        self._log_request("GET", url, **kwargs)
        response = self.session.get(url, **kwargs)
        self._log_response(response)
        return response

    def post(self, endpoint, **kwargs):
        """Send POST request."""
        url = f"{self.base_url}{endpoint}"
        self._log_request("POST", url, **kwargs)
        response = self.session.post(url, **kwargs)
        self._log_response(response)
        return response

    def put(self, endpoint, **kwargs):
        """Send PUT request."""
        url = f"{self.base_url}{endpoint}"
        self._log_request("PUT", url, **kwargs)
        response = self.session.put(url, **kwargs)
        self._log_response(response)
        return response

    def patch(self, endpoint, **kwargs):
        """Send PATCH request."""
        url = f"{self.base_url}{endpoint}"
        self._log_request("PATCH", url, **kwargs)
        response = self.session.patch(url, **kwargs)
        self._log_response(response)
        return response

    def delete(self, endpoint, **kwargs):
        """Send DELETE request."""
        url = f"{self.base_url}{endpoint}"
        self._log_request("DELETE", url, **kwargs)
        response = self.session.delete(url, **kwargs)
        self._log_response(response)
        return response

    def close(self):
        """Close the HTTP session."""
        self.session.close()
        logger.info("API session closed")
