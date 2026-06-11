"""
Config — Typed Configuration Model
====================================

WHY PYDANTIC:
    - Validates config at load time (fail fast on bad config)
    - Type safety (IDE autocomplete, no typos)
    - Default values (works without env file for local dev)
    - Environment variable override via model_config

USAGE:
    config = AppConfig.load("dev")
    config.base_url  → "https://www.saucedemo.com"
    config.headless   → True
"""

import json
import os
import logging
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

# Project root (two levels up from config/)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@dataclass
class ViewportConfig:
    """Browser viewport configuration."""
    width: int = 1280
    height: int = 720


@dataclass
class CredentialsConfig:
    """Test credentials — loaded from env file, overridable via env vars."""
    standard_user: str = "standard_user"
    password: str = "secret_sauce"


@dataclass
class AppConfig:
    """
    Master configuration for the test framework.

    All settings are typed with defaults. Override via:
    1. Environment file (environments/dev.json)
    2. Environment variables (BASE_URL, BROWSER, HEADLESS)
    3. CLI (custom pytest addoption — implemented in conftest)

    Load priority: env vars > env file > defaults
    """
    # Application
    base_url: str = "https://www.saucedemo.com"
    api_base_url: str = "https://jsonplaceholder.typicode.com"

    # Browser
    browser: str = "chromium"
    headless: bool = True
    timeout: int = 30000

    # Viewport
    viewport: ViewportConfig = field(default_factory=ViewportConfig)

    # Credentials
    credentials: CredentialsConfig = field(default_factory=CredentialsConfig)

    # Framework
    screenshot_on_failure: bool = True
    trace_on_failure: bool = True
    log_level: str = "INFO"

    @classmethod
    def load(cls, env_name: str = "dev") -> "AppConfig":
        """
        Load config with the following priority:
        1. Defaults (defined above)
        2. Environment file (environments/<env_name>.json)
        3. Environment variables (override specific fields)

        Args:
            env_name: Environment name ("dev", "staging", "prod")

        Returns:
            AppConfig instance with all settings resolved
        """
        config = cls()

        # Step 1: Load from environment file
        env_file = os.path.join(PROJECT_ROOT, "environments", f"{env_name}.json")
        if os.path.exists(env_file):
            logger.info(f"Loading config from: {env_file}")
            with open(env_file, "r") as f:
                env_data = json.load(f)

            # Apply env file values
            for key, value in env_data.items():
                if key == "viewport" and isinstance(value, dict):
                    config.viewport = ViewportConfig(**value)
                elif key == "credentials" and isinstance(value, dict):
                    config.credentials = CredentialsConfig(**value)
                elif hasattr(config, key):
                    setattr(config, key, value)
        else:
            logger.warning(f"Environment file not found: {env_file}, using defaults")

        # Step 2: Override with environment variables (highest priority)
        if os.environ.get("BASE_URL"):
            config.base_url = os.environ["BASE_URL"]
        if os.environ.get("API_BASE_URL"):
            config.api_base_url = os.environ["API_BASE_URL"]
        if os.environ.get("BROWSER"):
            config.browser = os.environ["BROWSER"]
        if os.environ.get("HEADLESS"):
            config.headless = os.environ["HEADLESS"].lower() == "true"
        if os.environ.get("TIMEOUT"):
            config.timeout = int(os.environ["TIMEOUT"])

        logger.info(f"Config loaded — env={env_name}, base_url={config.base_url}, "
                     f"browser={config.browser}, headless={config.headless}")
        return config
