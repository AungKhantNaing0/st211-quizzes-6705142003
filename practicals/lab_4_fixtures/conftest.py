import pytest
from practicals.lab_2_test_design.bank_account import BankAccount

@pytest.fixture
def empty_account():
    return BankAccount()

@pytest.fixture
def funded_account():
    return BankAccount(800)

@pytest.fixture
def sample_users():
    return [
        {"name": "Maya", "role": "admin"},
        {"name": "Kai", "role": "user"},
        {"name": "Nora", "role": "user"},
    ]

@pytest.fixture
def make_account():
    return BankAccount

@pytest.fixture(scope="session")
def loaded_config():
    return {"environment": "testing", "timeout": 15}
