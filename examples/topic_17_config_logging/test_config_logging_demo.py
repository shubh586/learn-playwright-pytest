"""
Topic 17-20: Config, Logging, Screenshots — Examples
======================================================
Run: pytest examples/topic_17_config_logging/ -v

Demonstrates config loading, logging patterns, and screenshot capture.
"""

import pytest
import logging
import os
from config.config import AppConfig
from utils.data_loader import load_json

logger = logging.getLogger(__name__)


# =============================================================================
# EXAMPLE 1: Config management
# =============================================================================

class TestConfigManagement:
    """Config system demonstrations."""

    def test_load_default_config(self):
        """Config loads with sensible defaults even without env file."""
        config = AppConfig()
        assert config.base_url == "https://www.saucedemo.com"
        assert config.browser == "chromium"
        assert config.headless is True
        assert config.timeout == 30000

    def test_load_dev_environment(self):
        """Config loads from environments/dev.json."""
        config = AppConfig.load("dev")
        assert config.base_url == "https://www.saucedemo.com"
        assert config.viewport.width == 1280
        assert config.viewport.height == 720

    def test_config_env_var_override(self, monkeypatch):
        """
        Environment variables override file config.
        monkeypatch is a PyTest fixture for temp env vars.
        """
        monkeypatch.setenv("BASE_URL", "https://override.example.com")
        config = AppConfig.load("dev")
        assert config.base_url == "https://override.example.com"

    def test_config_missing_env_file(self):
        """Config falls back to defaults for unknown environments."""
        config = AppConfig.load("nonexistent")
        assert config.base_url == "https://www.saucedemo.com"


# =============================================================================
# EXAMPLE 2: Logging patterns
# =============================================================================

class TestLoggingPatterns:
    """Demonstrates proper logging in test automation."""

    def test_logger_per_module(self):
        """Each module gets its own logger via __name__."""
        logger.info("This log comes from the example test module")
        logger.debug("Debug messages only show with --log-cli-level=DEBUG")
        assert True

    def test_structured_log_message(self):
        """Log messages should include context for debugging."""
        user = "standard_user"
        action = "login"
        logger.info(f"Action: {action} | User: {user} | Status: attempting")
        # Simulate success
        logger.info(f"Action: {action} | User: {user} | Status: success")
        assert True

    def test_log_levels_hierarchy(self):
        """
        Log levels: DEBUG < INFO < WARNING < ERROR < CRITICAL
        Only messages at or above the configured level are shown.
        """
        logger.debug("LEVEL 1: Debug — internal diagnostics")
        logger.info("LEVEL 2: Info — normal operations")
        logger.warning("LEVEL 3: Warning — unexpected but recoverable")
        logger.error("LEVEL 4: Error — test failure context")
        logger.critical("LEVEL 5: Critical — framework failure")
        assert True


# =============================================================================
# EXAMPLE 3: Data-driven with external files
# =============================================================================

class TestDataDriven:
    """Demonstrates loading test data from external files."""

    def test_load_json_data(self):
        """Load test data from test_data/login_data.json."""
        data = load_json("login_data.json")
        assert isinstance(data, list)
        assert len(data) > 0
        assert "username" in data[0]
        assert "password" in data[0]

    @pytest.mark.parametrize("test_case", load_json("login_data.json"),
        ids=[d["description"] for d in load_json("login_data.json")])
    def test_login_data_has_required_fields(self, test_case):
        """Each test case in the data file has required fields."""
        assert "username" in test_case
        assert "password" in test_case
        assert "expected_result" in test_case
        assert test_case["expected_result"] in ("success", "error")


# =============================================================================
# EXAMPLE 4: Mocking
# =============================================================================

class TestMockingPatterns:
    """Demonstrates unittest.mock patterns."""

    def test_mock_config_loading(self, monkeypatch):
        """
        monkeypatch is PyTest's built-in way to mock.
        It automatically undoes changes after the test.
        """
        monkeypatch.setenv("BASE_URL", "https://mocked.example.com")
        url = os.environ.get("BASE_URL", "default")
        assert url == "https://mocked.example.com"

    def test_mock_with_unittest_mock(self):
        """Using unittest.mock for more complex mocking."""
        from unittest.mock import Mock, patch

        # Create a mock API client
        mock_api = Mock()
        mock_api.get_user.return_value.status_code = 200
        mock_api.get_user.return_value.json.return_value = {
            "data": {"id": 1, "name": "Mocked User"}
        }

        # Use the mock
        response = mock_api.get_user(1)
        assert response.status_code == 200
        assert response.json()["data"]["name"] == "Mocked User"

        # Verify it was called correctly
        mock_api.get_user.assert_called_once_with(1)

    def test_patch_decorator(self):
        """Patch replaces an object for the duration of the test."""
        from unittest.mock import patch

        with patch("config.config.os.path.exists") as mock_exists:
            mock_exists.return_value = False
            config = AppConfig.load("nonexistent_env")
            # Config should use defaults since file "doesn't exist"
            assert config.base_url == "https://www.saucedemo.com"

    def test_side_effect_for_errors(self):
        """Use side_effect to simulate exceptions."""
        from unittest.mock import Mock

        mock_api = Mock()
        mock_api.get_user.side_effect = ConnectionError("Network down")

        with pytest.raises(ConnectionError, match="Network down"):
            mock_api.get_user(1)
