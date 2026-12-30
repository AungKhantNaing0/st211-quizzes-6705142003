import pytest
from practicals.lab_2_test_design.bank_account import BankAccount

def test_deposit_with_manual_setup():
    account = BankAccount(140)
    assert account.deposit(25) == 165

def test_withdrawal_with_manual_setup():
    account = BankAccount(140)
    assert account.withdraw(35) == 105

@pytest.fixture
def account():
    return BankAccount(140)

def test_deposit_with_fixture(account):
    assert account.deposit(25) == 165

def test_withdrawal_with_fresh_fixture(account):
    assert account.withdraw(35) == 105
