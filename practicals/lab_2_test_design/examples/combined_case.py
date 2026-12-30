# Anti-pattern: several unrelated actions are checked only at the end.
# Prefer the separate, descriptive tests in test_account_cases.py.
from practicals.lab_2_test_design.bank_account import BankAccount

def test_multiple_actions_in_one_case():
    account = BankAccount(100)
    account.deposit(40)
    account.withdraw(15)
    account.deposit(10)
    assert account.balance == 135
