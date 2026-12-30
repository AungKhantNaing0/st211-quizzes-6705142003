import pytest
from .calculator import add, divide

def test_adding_positive_numbers():
    assert add(12, 8) == 20

def test_adding_opposite_numbers():
    assert add(-6, 6) == 0

def test_adding_zero():
    assert add(15, 0) == 15

def test_integer_division():
    assert divide(24, 6) == 4

def test_fractional_division():
    assert divide(5, 2) == 2.5

def test_zero_divisor():
    with pytest.raises(ValueError, match="zero"):
        divide(12, 0)
