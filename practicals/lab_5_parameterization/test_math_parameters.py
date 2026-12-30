import pytest
from .math_functions import is_even, factorial

@pytest.mark.parametrize("number", [-4, 0, 2, 12, 100])
def test_even_values(number):
    assert is_even(number)

@pytest.mark.parametrize("number", [-3, 1, 7, 15, 99])
def test_odd_values(number):
    assert not is_even(number)

@pytest.mark.parametrize("n,expected", [(0,1),(1,1),(2,2),(3,6),(4,24),(5,120),(6,720)])
def test_factorials(n, expected):
    assert factorial(n) == expected

def test_negative_factorial():
    with pytest.raises(ValueError):
        factorial(-2)

@pytest.mark.parametrize("x", [2, 4, 6])
@pytest.mark.parametrize("y", [10, 20])
def test_stacked_parameters(x, y):
    assert x + y > y
    assert (x + y) % 2 == 0
