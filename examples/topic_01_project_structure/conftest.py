"""
Example conftest.py — Local to topic_01 examples
=================================================
This demonstrates how conftest.py at different levels provides
fixtures scoped to that directory's tests.
"""

import pytest


@pytest.fixture
def project_name():
    """A simple fixture that provides the project name."""
    return "playwright-pytest-framework"


@pytest.fixture
def sample_config():
    """
    Example fixture returning a config dictionary.

    In production, this would load from environments/dev.json.
    For now, it's hardcoded to demonstrate fixture mechanics.
    """
    return {
        "base_url": "https://www.saucedemo.com",
        "browser": "chromium",
        "headless": True,
        "timeout": 30000,
    }
