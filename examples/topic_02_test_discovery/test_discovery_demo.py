"""
Topic 2: Test Discovery — Examples
====================================
Run: pytest examples/topic_02_test_discovery/ -v
     pytest examples/topic_02_test_discovery/ --collect-only
"""

import pytest


# =============================================================================
# EXAMPLE 1: Functions discovered by naming convention
# =============================================================================

def test_basic_discovery():
    """Discovered: starts with 'test_'"""
    assert 1 + 1 == 2


def test_another_discovered():
    """Also discovered"""
    assert "hello".upper() == "HELLO"


def helper_not_discovered():
    """NOT discovered: doesn't start with 'test_'"""
    return "I am a helper"


def validate_something():
    """NOT discovered: doesn't start with 'test_'"""
    return True


# =============================================================================
# EXAMPLE 2: Classes discovered by naming convention
# =============================================================================

class TestDiscoveryInClass:
    """Discovered: starts with 'Test'"""

    def test_method_one(self):
        """Discovered: method starts with 'test_'"""
        assert True

    def test_method_two(self):
        """Discovered"""
        assert True

    def helper_method(self):
        """NOT discovered: doesn't start with 'test_'"""
        return "helper"


class HelperClass:
    """NOT discovered: doesn't start with 'Test'"""

    def test_this_is_ignored(self):
        """NOT discovered: parent class not matched"""
        assert True


# This class has __init__, so PyTest will skip it
# (uncomment to see the behavior)
# class TestWithInit:
#     def __init__(self):
#         self.data = "something"
#
#     def test_will_not_run(self):
#         assert True


# =============================================================================
# EXAMPLE 3: Node IDs — running specific tests
# =============================================================================
# Run these individually using node IDs:
#   pytest "examples/topic_02_test_discovery/test_discovery_demo.py::test_basic_discovery" -v
#   pytest "examples/topic_02_test_discovery/test_discovery_demo.py::TestDiscoveryInClass::test_method_one" -v

def test_node_id_example():
    """
    Every test has a unique node ID in the format:
        file_path::class_name::test_name  (for class methods)
        file_path::test_name              (for functions)

    Node IDs are used for:
    - Running specific tests
    - Filtering in CI
    - Identifying failures in reports
    """
    assert True


# =============================================================================
# EXAMPLE 4: Keyword-based filtering (-k flag)
# =============================================================================
# Run only "login" tests:  pytest -k "login" -v
# Run "login" but not "invalid":  pytest -k "login and not invalid" -v

def test_login_valid():
    """Matches: -k "login", -k "valid", -k "login and valid" """
    assert True


def test_login_invalid():
    """Matches: -k "login", -k "invalid", -k "login and not valid" """
    assert True


def test_signup_flow():
    """Matches: -k "signup", -k "flow" """
    assert True
