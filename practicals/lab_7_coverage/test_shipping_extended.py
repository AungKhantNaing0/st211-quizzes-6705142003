import pytest
from .shipping import calculate_shipping, free_shipping_eligible

@pytest.mark.parametrize("weight,express,expected", [
    (1, False, 2), (100, False, 200), (101, False, 252),
    (12, True, 36), (110, True, 380),
])
def test_shipping_paths(weight, express, expected):
    assert calculate_shipping(weight, express) == expected

@pytest.mark.parametrize("weight", [0, -2])
def test_invalid_weight(weight):
    with pytest.raises(ValueError):
        calculate_shipping(weight)

@pytest.mark.parametrize("total,expected", [(999, False), (1000, True), (1200, True)])
def test_free_shipping_boundary(total, expected):
    assert free_shipping_eligible(total) is expected
