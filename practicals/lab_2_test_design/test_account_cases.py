import pytest
from .bank_account import BankAccount

def test_deposit_increases_balance_using_aaa():
    # Arrange
    account = BankAccount(250)
    # Act
    result = account.deposit(75)
    # Assert
    assert result == 325
    assert account.balance == 325

def test_withdrawal_decreases_balance_independently():
    account = BankAccount(250)
    assert account.withdraw(40) == 210

def test_withdrawing_full_balance_leaves_zero():
    account = BankAccount(90)
    assert account.withdraw(90) == 0

def test_negative_deposit_preserves_balance():
    account = BankAccount(80)
    with pytest.raises(ValueError):
        account.deposit(-10)
    assert account.balance == 80

def test_zero_deposit_is_rejected():
    with pytest.raises(ValueError):
        BankAccount().deposit(0)

def test_overdraft_is_rejected_without_mutation():
    account = BankAccount(70)
    with pytest.raises(ValueError, match="Insufficient"):
        account.withdraw(71)
    assert account.balance == 70

def test_negative_withdrawal_does_not_create_money():
    account = BankAccount(70)
    with pytest.raises(ValueError):
        account.withdraw(-5)
    assert account.balance == 70
