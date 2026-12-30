import pytest
from .input_validation import validate_email, validate_age

@pytest.mark.parametrize("address", ["someone@example.org", "student@mail.example.com", "a+b@example.net"])
def test_valid_email(address):
    assert validate_email(address) is True

@pytest.mark.parametrize("address", ["example.org", "student@", "@example.org", "a@domain"])
def test_invalid_email(address):
    with pytest.raises(ValueError):
        validate_email(address)

@pytest.mark.parametrize("age", [0, 21, 150])
def test_valid_age(age):
    assert validate_age(age) is True

@pytest.mark.parametrize("age", [-1, 151])
def test_age_outside_range(age):
    with pytest.raises(ValueError):
        validate_age(age)

@pytest.mark.parametrize("age", ["21", 21.5, True])
def test_wrong_age_type(age):
    with pytest.raises(TypeError):
        validate_age(age)
