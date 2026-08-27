class BankAccount:
    """用一个对象同时保存账户状态，并提供管理余额的方法。"""

    def __init__(self, owner: str, balance: float = 0):
        """创建账户；owner 是账户名，balance 是初始余额。"""
        # TODO：把两个参数保存为实例属性。
        raise NotImplementedError

    def deposit(self, amount: float) -> float:
        """存入正数金额，更新并返回余额。"""
        raise NotImplementedError

    def withdraw(self, amount: float) -> float:
        """取出正数金额；余额不足时抛出 ValueError，否则返回新余额。"""
        raise NotImplementedError

    def get_balance(self) -> float:
        """返回当前余额，不改变账户状态。"""
        raise NotImplementedError
