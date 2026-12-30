import sys
import pytest

@pytest.mark.skip(reason="Example: future feature is not implemented")
def test_unavailable_feature():
    raise NotImplementedError

@pytest.mark.skipif(sys.version_info < (3, 10), reason="Requires Python 3.10+")
def test_supported_python():
    assert sys.version_info >= (3, 10)

@pytest.mark.xfail(reason="Demonstration of an intentionally wrong assertion")
def test_expected_failure():
    assert 8 * 3 == 25

@pytest.mark.xfail(reason="Demonstration of a previously failing assertion", strict=False)
def test_unexpected_pass():
    assert 8 * 3 == 24
