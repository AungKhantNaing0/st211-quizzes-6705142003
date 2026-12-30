import pytest
from unittest.mock import Mock

def test_undefined_methods_return_mocks():
    sample = Mock()
    for result in (sample.some_method(), sample.anything(), sample.whatever(1, 2, 3)):
        assert isinstance(result, Mock)
    sample.whatever.assert_called_once_with(1, 2, 3)

def test_constant_return_value():
    sample = Mock()
    sample.get_status.return_value = "OK"
    assert [sample.get_status() for _ in range(3)] == ["OK"] * 3
    sample.get_status.return_value = 123
    assert sample.get_status() == 123

@pytest.mark.parametrize("exception_type", [ValueError, RuntimeError])
def test_exception_side_effect(exception_type):
    sample = Mock()
    sample.login.side_effect = exception_type("Invalid credentials")
    with pytest.raises(exception_type, match="Invalid credentials"):
        sample.login()

def test_sequence_side_effect():
    sample = Mock()
    sample.get_data.side_effect = ["A", "B", "C"]
    assert [sample.get_data() for _ in range(3)] == ["A", "B", "C"]
    with pytest.raises(StopIteration):
        sample.get_data()

def test_short_sequence():
    sample = Mock()
    sample.get_data.side_effect = [10, 20]
    assert sample.get_data() == 10
    assert sample.get_data() == 20
    with pytest.raises(StopIteration):
        sample.get_data()

def test_list_return_value_is_not_a_sequence_of_calls():
    sample = Mock()
    sample.get_data.return_value = ["A", "B", "C"]
    assert sample.get_data() == ["A", "B", "C"]
    assert sample.get_data() == ["A", "B", "C"]

def test_callable_side_effect_uses_input():
    sample = Mock()
    sample.calculate.side_effect = lambda value: value * 2
    assert sample.calculate(7) == 14
    assert sample.calculate(-3) == -6

def test_constant_vs_function():
    sample = Mock()
    sample.fetch.return_value = "STATIC"
    assert sample.fetch("hello") == sample.fetch("world") == "STATIC"
    sample.fetch.side_effect = str.upper
    assert sample.fetch("hello") == "HELLO"
    assert sample.fetch("world") == "WORLD"

def test_returning_exception_is_not_raising_exception():
    sample = Mock()
    sample.fetch.return_value = RuntimeError("Boom")
    assert isinstance(sample.fetch(), RuntimeError)
    sample.fetch.side_effect = RuntimeError("Boom")
    with pytest.raises(RuntimeError, match="Boom"):
        sample.fetch()
