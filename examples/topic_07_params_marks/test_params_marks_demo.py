"""
Topic 7 & 8: Parameterization, Marks & Organization — Examples
================================================================
Run: pytest examples/topic_07_params_marks/ -v
     pytest examples/topic_07_params_marks/ -m smoke -v
     pytest examples/topic_07_params_marks/ -k "login" -v
     pytest examples/topic_07_params_marks/ --collect-only
"""

import pytest
import sys


# =============================================================================
# EXAMPLE 1: Basic parameterization
# =============================================================================

@pytest.mark.parametrize("input_val,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
    (0, 0),
    (-1, -2),
])
def test_double(input_val, expected):
    """5 test cases generated from ONE function."""
    assert input_val * 2 == expected


# =============================================================================
# EXAMPLE 2: Parameterization with IDs (readable names)
# =============================================================================

@pytest.mark.parametrize("username,password,expected_result", [
    pytest.param("standard_user", "secret_sauce", "success",
                 id="valid-standard-user"),
    pytest.param("locked_out_user", "secret_sauce", "locked",
                 id="locked-user-rejected"),
    pytest.param("", "secret_sauce", "error",
                 id="empty-username-error"),
    pytest.param("standard_user", "", "error",
                 id="empty-password-error"),
])
def test_login_scenarios(username, password, expected_result):
    """
    Production pattern: login test matrix.
    Each param set becomes a named test case in reports.
    """
    # In real tests, this would interact with the login page
    if not username or not password:
        result = "error"
    elif username == "locked_out_user":
        result = "locked"
    else:
        result = "success"
    assert result == expected_result


# =============================================================================
# EXAMPLE 3: Stacked parametrize (cartesian product)
# =============================================================================

@pytest.mark.parametrize("browser", ["chromium", "firefox"])
@pytest.mark.parametrize("viewport", ["desktop", "mobile"])
def test_cross_browser_viewport(browser, viewport):
    """
    4 test cases: chromium×desktop, chromium×mobile, firefox×desktop, firefox×mobile
    This is how cross-browser testing works at scale.
    """
    assert browser in ["chromium", "firefox", "webkit"]
    assert viewport in ["desktop", "mobile", "tablet"]


# =============================================================================
# EXAMPLE 4: Marks — smoke, regression, skip, xfail
# =============================================================================

@pytest.mark.smoke
def test_smoke_homepage():
    """
    Smoke test — runs on EVERY commit in CI.
    Run: pytest -m smoke -v
    """
    assert True  # In real code: verify homepage loads


@pytest.mark.smoke
@pytest.mark.ui
def test_smoke_login():
    """
    Multiple marks: this is both a smoke test AND a UI test.
    Run: pytest -m "smoke and ui" -v
    """
    assert True


@pytest.mark.regression
def test_regression_full_checkout():
    """
    Regression test — runs nightly, not on every commit.
    Run: pytest -m regression -v
    """
    assert True


@pytest.mark.slow
def test_slow_data_processing():
    """
    Marked as slow — excluded from fast CI runs.
    Run all except slow: pytest -m "not slow" -v
    """
    import time
    time.sleep(0.1)  # Simulating slow operation
    assert True


# =============================================================================
# EXAMPLE 5: skip and skipif
# =============================================================================

@pytest.mark.skip(reason="Feature not yet implemented - JIRA-5678")
def test_future_feature():
    """This test is always skipped with a documented reason."""
    assert False  # Would fail, but it's skipped


@pytest.mark.skipif(
    sys.platform == "win32",
    reason="This test uses Linux-specific features"
)
def test_linux_only_feature():
    """Skipped on Windows, runs on Linux/Mac."""
    assert True


# =============================================================================
# EXAMPLE 6: xfail (expected failure)
# =============================================================================

@pytest.mark.xfail(reason="Known bug: JIRA-1234 - login redirect broken")
def test_known_bug():
    """
    xfail = expected to fail.
    - If it FAILS → marked as xfail (expected, no alarm)
    - If it PASSES → marked as xpass (unexpected, investigate!)

    Production use: mark tests for known bugs without removing them.
    When the bug is fixed, the test automatically becomes xpass,
    signaling that you should remove the xfail marker.
    """
    # This simulates a known bug
    buggy_result = False
    assert buggy_result  # Expected to fail


@pytest.mark.xfail(reason="Bug JIRA-9999", strict=True)
def test_strict_xfail():
    """
    strict=True: If the test PASSES, it's treated as a FAILURE.
    This is useful to force someone to update the marker when a bug is fixed.
    """
    assert False  # Expected to fail; if it passes, strict makes it an error


# =============================================================================
# EXAMPLE 7: Parametrize with marks (mark specific params)
# =============================================================================

@pytest.mark.parametrize("endpoint,expected_status", [
    pytest.param("/", 200, id="homepage"),
    pytest.param("/products", 200, id="products-page"),
    pytest.param("/nonexistent", 404, id="missing-page",
                 marks=pytest.mark.xfail(reason="404 handler not implemented")),
    pytest.param("/admin", 403, id="admin-forbidden",
                 marks=pytest.mark.smoke),
])
def test_endpoint_status(endpoint, expected_status):
    """
    Individual parameter sets can have their own marks.
    The /nonexistent case is expected to fail.
    The /admin case is also a smoke test.
    """
    # Simulated status codes
    status_map = {"/": 200, "/products": 200, "/admin": 403}
    actual = status_map.get(endpoint, 500)  # Returns 500 for unknown
    assert actual == expected_status


# =============================================================================
# EXAMPLE 8: Class-level organization with marks
# =============================================================================

@pytest.mark.ui
@pytest.mark.regression
class TestProductPage:
    """
    All tests in this class inherit @ui and @regression marks.
    Run: pytest -m "ui and regression" -v
    """

    def test_product_list_loads(self):
        assert True

    def test_product_sort_by_price(self):
        assert True

    @pytest.mark.smoke  # This test is also smoke
    def test_add_to_cart(self):
        """This test has marks: ui + regression + smoke"""
        assert True
