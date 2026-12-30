# Anti-pattern: the second case depends on the first case mutating this object.
from practicals.lab_2_test_design.bank_account import BankAccount

shared = BankAccount(100)

def test_a_deposit():
    assert shared.deposit(30) == 130

def test_b_withdraw():
    assert shared.withdraw(20) == 110
