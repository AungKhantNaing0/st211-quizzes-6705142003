import pytest

@pytest.fixture
def fresh_buffer():
    return []

@pytest.fixture(scope="module")
def module_settings():
    return ("UTC", "UTF-8")

def test_function_fixture_can_be_modified(fresh_buffer, module_settings):
    fresh_buffer.append("new")
    assert fresh_buffer == ["new"]
    assert module_settings[0] == "UTC"

def test_function_fixture_does_not_keep_old_state(fresh_buffer, module_settings):
    assert fresh_buffer == []
    assert module_settings[1] == "UTF-8"
