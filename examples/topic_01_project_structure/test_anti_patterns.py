"""
ANTI-PATTERN EXAMPLES — What NOT to do
========================================

These are real mistakes engineers make. Study them so you don't repeat them.

NOTE: These are intentionally BAD examples for educational purposes.
      DO NOT copy these patterns into production code.
"""


# =============================================================================
# ANTI-PATTERN 1: Hardcoded values in tests
# =============================================================================
def test_hardcoded_url_bad():
    """
    BAD: URL hardcoded in the test.

    Why this is bad:
    - Same URL repeated across 50 test files
    - Changing environment means editing every file
    - Different engineers might use different URLs

    What experienced engineers do:
    - Use a config fixture that loads from environment files
    - URL is defined ONCE in environments/dev.json
    """
    url = "https://www.saucedemo.com"  # BAD: hardcoded
    assert url.startswith("https")


def test_config_fixture_good(sample_config):
    """
    GOOD: URL comes from a fixture.

    Benefits:
    - Single source of truth
    - Switch environments by changing one config file
    - Tests are environment-agnostic
    """
    url = sample_config["base_url"]  # GOOD: from fixture
    assert url.startswith("https")


# =============================================================================
# ANTI-PATTERN 2: Test file with helper functions that look like tests
# =============================================================================
def test_create_user():
    """This IS a test — it has assertions."""
    user = {"name": "John", "role": "admin"}
    assert user["name"] == "John"


# BAD: This function starts with "test_" but it's a helper, not a test.
# PyTest WILL discover and run it. If it has no assertions, it always passes.
# This creates a false sense of test coverage.
#
# def test_generate_data():   # <-- BAD name for a helper
#     return {"name": "John", "role": "admin"}
#
# GOOD: Name helpers without the "test_" prefix
def generate_test_data():  # GOOD: not discovered by PyTest
    return {"name": "John", "role": "admin"}


# =============================================================================
# ANTI-PATTERN 3: Fat test file with unrelated tests
# =============================================================================
# BAD: Login tests, checkout tests, and profile tests all in one file.
# This makes the file grow to 1000+ lines and becomes unmaintainable.
#
# GOOD: Split by feature area:
#   tests/ui/test_login.py
#   tests/ui/test_checkout.py
#   tests/ui/test_profile.py
def test_demonstrates_single_responsibility():
    """Each test file should cover ONE feature area."""
    assert True
