import pytest
from .roman import convert, to_integer, to_roman

EXAMPLES = [
    ("I", 1), ("V", 5), ("III", 3), ("IV", 4), ("IX", 9),
    ("XL", 40), ("XC", 90), ("CD", 400), ("CM", 900),
    ("XIV", 14), ("MCMXCIV", 1994), ("MMXXVI", 2026), ("MMMCMXCIX", 3999),
]

@pytest.mark.parametrize("roman,number", EXAMPLES)
def test_roman_to_number(roman, number):
    assert convert(roman) == number

@pytest.mark.parametrize("roman,number", EXAMPLES)
def test_number_to_roman(roman, number):
    assert to_roman(number) == roman

@pytest.mark.parametrize("text", ["xiv", " XIV ", "xIv"])
def test_case_and_whitespace_normalized(text):
    assert to_integer(text) == 14

@pytest.mark.parametrize("invalid", ["", " ", "IIII", "VV", "VX", "IL", "IC", "XXC", "ABC", "MMMM", "IIV"])
def test_malformed_numeral(invalid):
    with pytest.raises(ValueError):
        convert(invalid)

@pytest.mark.parametrize("number", [-1, 0, 4000])
def test_out_of_range(number):
    with pytest.raises(ValueError):
        to_roman(number)

@pytest.mark.parametrize("number", [True, 2.5, "21", None])
def test_wrong_number_type(number):
    with pytest.raises(TypeError):
        to_roman(number)

def test_wrong_numeral_type():
    with pytest.raises(TypeError):
        to_integer(21)

def test_round_trip_all_supported_numbers():
    for number in range(1, 4000):
        assert to_integer(to_roman(number)) == number
