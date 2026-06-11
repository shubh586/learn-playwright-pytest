"""
Example: Project Structure Demonstration
==========================================
This example shows the structure concepts in action.

RUN THIS FILE:
    cd playwright-pytest-framework
    pytest examples/topic_01_project_structure/ -v

WHAT TO OBSERVE:
    1. PyTest discovers tests by file naming (test_*.py)
    2. PyTest discovers test functions by naming (test_*)
    3. conftest.py provides fixtures automatically
    4. The folder structure maps to test organization
"""


# =============================================================================
# EXAMPLE 1: How PyTest discovers tests
# =============================================================================
# This function WILL be discovered because it starts with "test_"
def test_function_is_discovered():
    """PyTest finds this because it matches python_functions = test_*"""
    assert True


# This function will NOT be discovered (no test_ prefix)
def helper_function():
    """PyTest ignores this — it doesn't match the test pattern."""
    return "I am a helper, not a test"


# =============================================================================
# EXAMPLE 2: Test classes (alternative organization)
# =============================================================================
# This class WILL be discovered because it starts with "Test"
class TestGroupedTests:
    """
    In production, classes are used to group related tests.

    WHEN TO USE CLASSES:
    - When tests share setup/teardown logic
    - When tests logically belong together (e.g., all login tests)
    - When you need class-level fixtures

    WHEN TO USE FUNCTIONS:
    - For simple, independent tests
    - When no shared state is needed
    - Most production frameworks prefer functions + fixtures over classes
    """

    def test_addition(self):
        assert 1 + 1 == 2

    def test_subtraction(self):
        assert 5 - 3 == 2

    # This method will NOT be discovered (no test_ prefix)
    def setup_data(self):
        return {"key": "value"}


# =============================================================================
# EXAMPLE 3: Using a fixture from conftest.py
# =============================================================================
def test_fixture_from_conftest(project_name):
    """
    'project_name' is a fixture defined in the local conftest.py.
    PyTest automatically injects it — no import needed.

    This is dependency injection — one of PyTest's most powerful features.
    """
    assert project_name == "playwright-pytest-framework"


# =============================================================================
# EXAMPLE 4: Demonstrating the import structure
# =============================================================================
def test_import_structure():
    """
    Shows that our project structure enables clean imports.
    This is possible because:
    1. Root conftest.py adds project root to sys.path
    2. Every directory has __init__.py
    """
    # In a real test, you'd import page objects and utilities:
    # from pages.login_page import LoginPage
    # from utils.config_reader import ConfigReader
    #
    # For now, just verify the structure is importable
    import pages
    import utils
    import config
    import api
    assert True
