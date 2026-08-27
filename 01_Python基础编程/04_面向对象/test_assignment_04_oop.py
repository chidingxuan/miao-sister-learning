import pytest

from assignment_04_oop import BankAccount


def test_bank_account_updates_state_through_methods():
    account = BankAccount("小🐱姐", 100)
    assert account.deposit(50) == 150
    assert account.withdraw(40) == 110
    assert account.get_balance() == 110


def test_bank_account_rejects_overdraft():
    account = BankAccount("小🐱姐", 100)
    with pytest.raises(ValueError):
        account.withdraw(101)


def test_bank_account_rejects_non_positive_amounts():
    account = BankAccount("小🐱姐", 100)
    with pytest.raises(ValueError):
        account.deposit(0)
    with pytest.raises(ValueError):
        account.withdraw(-10)
