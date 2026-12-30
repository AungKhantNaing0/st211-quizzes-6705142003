# Run explicitly to see pytest's assertion failure report.
def test_deliberate_failure():
    assert 6 * 7 == 40
