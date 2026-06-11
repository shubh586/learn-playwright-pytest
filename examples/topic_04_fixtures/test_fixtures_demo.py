"""
Topic 4 & 5: Fixtures and Fixture Scopes — Examples
=====================================================
Run: pytest examples/topic_04_fixtures/ -v --setup-show
     (--setup-show reveals fixture setup/teardown order)
"""

import pytest
import logging

logger = logging.getLogger(__name__)


# =============================================================================
# EXAMPLE 1: Basic fixture (function scope — default)
# =============================================================================

@pytest.fixture
def user_data():
    """
    Simple data fixture. Created fresh for EACH test that requests it.
    No teardown needed — it's just data.
    """
    return {
        "username": "standard_user",
        "password": "secret_sauce",
        "full_name": "Standard User"
    }


def test_user_has_username(user_data):
    """PyTest injects user_data automatically — no import needed."""
    assert user_data["username"] == "standard_user"


def test_user_has_password(user_data):
    """Each test gets a FRESH copy of user_data."""
    assert "password" in user_data


# =============================================================================
# EXAMPLE 2: Yield fixture (with teardown)
# =============================================================================

@pytest.fixture
def temp_list():
    """
    Yield fixture pattern — the production standard.
    
    Everything BEFORE yield = SETUP
    yield value = what the test receives
    Everything AFTER yield = TEARDOWN (always runs, even on failure)
    """
    logger.info("SETUP: Creating temp list")
    data = [1, 2, 3]
    yield data
    logger.info("TEARDOWN: Cleaning up temp list")
    data.clear()


def test_temp_list_has_items(temp_list):
    assert len(temp_list) == 3


def test_temp_list_can_append(temp_list):
    temp_list.append(4)
    assert len(temp_list) == 4
    # After this test, teardown runs → data.clear()


# =============================================================================
# EXAMPLE 3: Fixture chain (fixtures using other fixtures)
# =============================================================================

@pytest.fixture
def base_config():
    """Level 1: Base configuration."""
    return {"base_url": "https://www.saucedemo.com", "timeout": 30000}


@pytest.fixture
def api_config(base_config):
    """Level 2: API config extends base config."""
    config = base_config.copy()
    config["api_prefix"] = "/api/v1"
    return config


@pytest.fixture
def authenticated_config(api_config):
    """Level 3: Adds auth token to API config."""
    config = api_config.copy()
    config["auth_token"] = "fake-jwt-token-12345"
    return config


def test_fixture_chain(authenticated_config):
    """
    This test receives authenticated_config, which was built from:
    base_config → api_config → authenticated_config

    PyTest resolves the ENTIRE chain automatically.
    Run with --setup-show to see the order.
    """
    assert "base_url" in authenticated_config
    assert "api_prefix" in authenticated_config
    assert "auth_token" in authenticated_config


# =============================================================================
# EXAMPLE 4: Fixture scopes
# =============================================================================

@pytest.fixture(scope="module")
def expensive_resource():
    """
    MODULE scope: created ONCE for this entire file.
    Simulates an expensive resource like a database connection.
    """
    logger.info("MODULE SETUP: Creating expensive resource (runs ONCE per file)")
    resource = {"connection": "db://localhost:5432", "pool_size": 10}
    yield resource
    logger.info("MODULE TEARDOWN: Destroying expensive resource")


@pytest.fixture(scope="session")
def global_config():
    """
    SESSION scope: created ONCE for the entire test run.
    This is where browser launch, config loading, etc. happen.
    """
    logger.info("SESSION SETUP: Loading global config (runs ONCE total)")
    return {"environment": "test", "debug": True}


def test_module_fixture_first(expensive_resource):
    """Uses the module-scoped fixture."""
    assert expensive_resource["pool_size"] == 10


def test_module_fixture_second(expensive_resource):
    """
    Same fixture instance — NOT recreated.
    Run with --setup-show to confirm.
    """
    assert expensive_resource["connection"].startswith("db://")


# =============================================================================
# EXAMPLE 5: Autouse fixture (applies automatically)
# =============================================================================

@pytest.fixture(autouse=True)
def log_test_execution(request):
    """
    Autouse fixture — runs for EVERY test in this file without
    being explicitly requested.

    Production use: logging, timing, setting up test context.
    """
    test_name = request.node.name
    logger.info(f"▶ STARTING: {test_name}")
    yield
    logger.info(f"✓ FINISHED: {test_name}")


# =============================================================================
# EXAMPLE 6: The request fixture (built-in)
# =============================================================================

@pytest.fixture
def test_metadata(request):
    """
    'request' is a special built-in fixture that gives you metadata
    about the current test:
    - request.node.name → test function name
    - request.node.nodeid → full node ID
    - request.param → parametrize value (if parameterized)
    - request.config → pytest config object
    """
    return {
        "test_name": request.node.name,
        "node_id": request.node.nodeid,
        "module": request.module.__name__,
    }


def test_request_fixture(test_metadata):
    """Demonstrates accessing test metadata via the request fixture."""
    assert test_metadata["test_name"] == "test_request_fixture"
    assert "topic_04" in test_metadata["node_id"]
