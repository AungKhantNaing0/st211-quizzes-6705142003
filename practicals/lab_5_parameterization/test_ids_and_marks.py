import pytest

users = [{"name": "Tony", "age": 20}, {"name": "Steve", "age": 25}]

@pytest.mark.parametrize("user", users)
def test_default_ids(user):
    assert isinstance(user["name"], str)

@pytest.mark.parametrize("user", users, ids=["rin", "ari"])
def test_custom_ids(user):
    assert user["age"] > 0

@pytest.mark.parametrize("value,expected", [
    pytest.param(2, 4, id="square-two"),
    pytest.param(4, 16, id="square-four"),
    pytest.param(6, 35, id="deliberate-mismatch",
                 marks=pytest.mark.xfail(reason="Demonstration of per-case xfail")),
])
def test_square(value, expected):
    assert value ** 2 == expected
