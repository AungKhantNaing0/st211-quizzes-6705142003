def test_empty_account_starts_at_zero(empty_account):
    assert empty_account.balance == 0

def test_funded_account_withdrawal(funded_account):
    assert funded_account.withdraw(300) == 500

def test_funded_account_is_reset(funded_account):
    assert funded_account.balance == 800
