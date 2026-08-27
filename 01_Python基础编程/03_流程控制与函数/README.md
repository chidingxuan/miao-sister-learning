# 03 流程控制与函数

## 目标

掌握条件、循环、`range` 和函数返回值，把重复计算封装为可调用的函数。

## 前置知识

已完成第2课，能够使用数字、字符串、列表和字典保存并读取数据。

## 学习顺序

1. 运行 `03_流程控制与函数.ipynb`。
2. 对照示例理解外层循环和内层循环的职责。
3. 完成乘法表和阶乘函数。
4. 运行 `python -m pytest 03_流程控制与函数/test_assignment_03_control.py -q`，目标 2 项测试。

## 作业契约

`multiplication_rows(size: int) -> list[str]` 返回从 1 到 `size` 的下三角乘法表，每个元素是一行；`factorial(number: int) -> int` 返回非负整数阶乘。
