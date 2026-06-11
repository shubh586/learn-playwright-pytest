"""
Tests > conftest.py (tests-level)
==================================
Fixtures shared across ALL test types (UI, API, smoke) but not
exposed to non-test code.

This sits between:
    root/conftest.py  →  tests/conftest.py  →  tests/ui/conftest.py
                                            →  tests/api/conftest.py
                                            →  tests/smoke/conftest.py
"""

# Shared test fixtures will be added as we build the framework
