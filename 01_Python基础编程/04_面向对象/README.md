# 04 面向对象

## 目标

理解类、实例属性、实例方法、封装和对象状态，通过一个银行账户模型组织数据与行为。

## 前置知识

已完成第3课，能够定义函数、传递参数并使用返回值组织重复逻辑。

## 学习顺序

1. 运行 `04_面向对象.ipynb`，观察 `self`、初始化方法和方法调用。
2. 区分“账户余额”这一状态与“存款、取款”这些行为。
3. 完成 `BankAccount`。
4. 运行 `python -m pytest 04_面向对象/test_assignment_04_oop.py -q`，目标 2 项测试。

## 作业契约

`BankAccount(owner, balance=0)` 保存账户名和余额；`deposit(amount)` 增加余额；`withdraw(amount)` 在余额足够时扣款；`get_balance()` 返回当前余额。金额必须为正数，余额不足时取款失败并抛出 `ValueError`。
