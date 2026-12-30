import pytest

def test_make_account_with_custom_balance(make_account):
    assert make_account(320).balance == 320

def test_factory_creates_independent_accounts(make_account):
    first = make_account(100)
    second = make_account(500)
    first.deposit(20)
    assert second.balance == 500
    assert first.balance == 120

@pytest.fixture
def make_user():
    created = []
    def create(name, role="user"):
        user = {"name": name, "role": role, "active": True}
        created.append(user)
        return user
    yield create
    created.clear()

def test_factory_default_role(make_user):
    assert make_user("Rin") == {"name": "Rin", "role": "user", "active": True}

def test_factory_custom_role(make_user):
    assert make_user("Ari", role="admin")["role"] == "admin"
