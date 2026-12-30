import pytest
from .number_finder import NumFinder

def test_unsorted_values():
    finder = NumFinder()
    finder.find([9, 3, 15, 7])
    assert (finder.smallest, finder.largest) == (3, 15)

def test_descending_values():
    assert NumFinder().find([8, 4, -2]) == (-2, 8)

def test_single_value():
    assert NumFinder().find([12]) == (12, 12)

def test_each_call_starts_fresh():
    finder = NumFinder()
    finder.find([0, 100])
    assert finder.find([20, 30]) == (20, 30)

def test_empty_input_rejected():
    with pytest.raises(ValueError):
        NumFinder().find([])
