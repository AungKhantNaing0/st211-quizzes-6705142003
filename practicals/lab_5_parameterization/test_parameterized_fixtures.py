import pytest

@pytest.fixture(params=["chrome", "firefox", "safari"])
def browser(request):
    # Simulated browser label; no browser is actually opened.
    yield request.param

def test_browser_name(browser):
    assert browser in {"chrome", "firefox", "safari"}

def test_browser_label_is_lowercase(browser):
    assert browser == browser.lower()

@pytest.fixture(params=["sqlite", "postgres", "mysql"])
def db_engine(request):
    return request.param

def test_supported_engine_label(db_engine):
    assert db_engine in {"sqlite", "postgres", "mysql"}
