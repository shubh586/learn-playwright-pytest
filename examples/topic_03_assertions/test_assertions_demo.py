"""
Topic 3: Assertions — Examples
================================
Run: pytest examples/topic_03_assertions/ -v
     pytest examples/topic_03_assertions/ -vv   (extra verbose diffs)
"""

import pytest


# =============================================================================
# EXAMPLE 1: Basic assertions with rich failure messages
# =============================================================================

def test_equality():
    """PyTest rewrites this to show both values on failure."""
    result = 2 + 2
    assert result == 4


def test_string_contains():
    message = "Login successful for user admin"
    assert "successful" in message


def test_list_equality():
    """On failure, PyTest shows a diff of the two lists."""
    expected = [1, 2, 3, 4, 5]
    actual = [1, 2, 3, 4, 5]
    assert actual == expected


def test_dict_comparison():
    """On failure, PyTest shows which keys/values differ."""
    expected = {"name": "John", "role": "admin", "active": True}
    actual = {"name": "John", "role": "admin", "active": True}
    assert actual == expected


# =============================================================================
# EXAMPLE 2: Assertion messages (shown ONLY on failure)
# =============================================================================

def test_with_message():
    """Custom messages add business context to failures."""
    status_code = 200
    assert status_code == 200, f"Expected 200 OK but got {status_code}"


def test_business_context_message():
    """
    Production pattern: assertion messages explain business impact.
    
    BAD:  assert result == True
    GOOD: assert user.is_active, f"User {user_id} should be active after registration"
    """
    user_active = True
    user_id = "USR-12345"
    assert user_active, f"User {user_id} should be active after registration"


# =============================================================================
# EXAMPLE 3: Exception assertions with pytest.raises
# =============================================================================

def test_raises_value_error():
    """Verify that the correct exception is raised."""
    with pytest.raises(ValueError):
        int("not_a_number")


def test_raises_with_match():
    """Verify exception message matches a pattern (regex)."""
    with pytest.raises(ValueError, match="invalid literal"):
        int("not_a_number")


def test_raises_and_inspect():
    """Capture the exception for detailed inspection."""
    with pytest.raises(ZeroDivisionError) as exc_info:
        1 / 0
    assert "division by zero" in str(exc_info.value)


def test_raises_key_error():
    """Common pattern: verify dict access raises KeyError."""
    data = {"name": "John"}
    with pytest.raises(KeyError):
        _ = data["nonexistent_key"]


# =============================================================================
# EXAMPLE 4: Approximate assertions (floating point)
# =============================================================================

def test_float_comparison():
    """
    0.1 + 0.2 = 0.30000000000000004 in Python.
    Without pytest.approx, this assertion would FAIL.
    """
    assert 0.1 + 0.2 == pytest.approx(0.3)


def test_approx_with_tolerance():
    """Specify custom absolute or relative tolerance."""
    assert 100.0 == pytest.approx(100.5, abs=1.0)
    assert 100.0 == pytest.approx(101.0, rel=0.02)  # 2% tolerance


def test_approx_list():
    """Works with lists too."""
    actual = [0.1 + 0.2, 0.2 + 0.3]
    expected = [0.3, 0.5]
    assert actual == pytest.approx(expected)


# =============================================================================
# EXAMPLE 5: Identity assertions (is / is not)
# =============================================================================

def test_none_check():
    """Use 'is None', not '== None'."""
    result = None
    assert result is None


def test_not_none():
    result = "something"
    assert result is not None


def test_boolean_identity():
    """Use 'is True' for strict boolean checks."""
    flag = True
    assert flag is True  # Strict: only True passes
    # assert flag  ← Less strict: any truthy value passes


# =============================================================================
# EXAMPLE 6: Collection assertions
# =============================================================================

def test_membership():
    roles = ["admin", "editor", "viewer"]
    assert "admin" in roles
    assert "superuser" not in roles


def test_subset():
    required_fields = {"name", "email"}
    response_fields = {"name", "email", "id", "created_at"}
    assert required_fields.issubset(response_fields)


def test_list_length():
    items = [1, 2, 3, 4, 5]
    assert len(items) == 5
    assert len(items) > 0


# =============================================================================
# EXAMPLE 7: Production pattern — API response assertion
# =============================================================================

def test_api_response_pattern():
    """
    Real-world pattern for asserting on API responses.
    Multiple assertions verify ONE logical behavior.
    """
    # Simulated API response
    response = type("Response", (), {
        "status_code": 200,
        "json": lambda self: {"id": 1, "name": "John", "email": "john@test.com"}
    })()

    # Status code check
    assert response.status_code == 200, f"API returned {response.status_code}"

    # Response body checks
    data = response.json()
    assert "id" in data, "Response missing 'id' field"
    assert data["name"] == "John"
    assert "@" in data["email"], f"Invalid email format: {data['email']}"
