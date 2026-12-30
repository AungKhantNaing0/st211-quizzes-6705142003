import pytest
from .access_control import check_access

@pytest.mark.parametrize("role,active,expected", [
    ("admin", True, "granted"), ("admin", False, "denied"),
    ("user", True, "denied"), ("user", False, "denied"),
])
def test_role_and_activity_combinations(role, active, expected):
    assert check_access(role, active) == expected
