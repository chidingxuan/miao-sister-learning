class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        raise NotImplementedError

    def deposit(self, amount: float) -> float:
        raise NotImplementedError

    def withdraw(self, amount: float) -> float:
        raise NotImplementedError

    def get_balance(self) -> float:
        raise NotImplementedError
