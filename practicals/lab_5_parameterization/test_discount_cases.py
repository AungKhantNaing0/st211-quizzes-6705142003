import pytest
from .discount import apply_discount

@pytest.mark.parametrize("price,percent,expected", [
    pytest.param(250, 0, 250, id="original-price"),
    pytest.param(250, 50, 125, id="half-price"),
    pytest.param(250, 100, 0, id="fully-discounted"),
    pytest.param(360, 25, 270, id="quarter-off"),
    pytest.param(99.99, 10, 89.991, id="decimal-price"),
])
def test_discount(price, percent, expected):
    assert apply_discount(price, percent) == pytest.approx(expected)

@pytest.mark.parametrize("percent", [-20, -1, 101, 150])
def test_invalid_discount(percent):
    with pytest.raises(ValueError):
        apply_discount(75, percent)
