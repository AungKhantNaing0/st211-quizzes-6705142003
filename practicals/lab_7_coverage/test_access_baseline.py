from .access_control import check_access

def test_active_administrator():
    assert check_access("admin", True) == "granted"

def test_inactive_regular_user():
    assert check_access("user", False) == "denied"
