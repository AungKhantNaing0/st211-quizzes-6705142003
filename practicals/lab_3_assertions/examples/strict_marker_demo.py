import pytest

@pytest.mark.unregistered_example
def test_unknown_marker():
    assert 2 + 3 == 5
