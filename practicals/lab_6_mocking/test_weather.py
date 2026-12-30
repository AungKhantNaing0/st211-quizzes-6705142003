import pytest
from unittest.mock import patch
from . import weather

def test_uncontrolled_description_has_valid_category():
    assert weather.describe_weather() in {"Freezing", "Cold", "Pleasant", "Hot"}

@pytest.mark.parametrize("temperature,expected", [
    (-2, "Freezing"), (0, "Cold"), (14, "Cold"),
    (15, "Pleasant"), (24, "Pleasant"), (25, "Hot"),
])
def test_controlled_temperature(temperature, expected):
    with patch.object(weather, "get_temperature", return_value=temperature):
        assert weather.describe_weather() == expected
