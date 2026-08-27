# 06 NumPy 数组

## 目标

理解 `ndarray` 的形状、切片、广播和向量化运算，避免用不必要的 Python 多层循环处理数值数组。

## 前置知识

已完成第5课，并已安装课程依赖；能够读懂函数调用和基本 NumPy 点积。

## 学习顺序

1. 安装课程依赖并运行 `06_NumPy数组.ipynb`。
2. 观察 `shape`、`axis` 和数组切片结果。
3. 完成按行归一化函数。
4. 运行 `python -m pytest 06_NumPy数组/test_assignment_06_numpy.py -q`，目标 2 项测试。

## 作业契约

`normalize_rows(values: numpy.ndarray) -> numpy.ndarray` 对二维数组的每一行除以该行元素之和，返回新数组，不修改调用者传入的数组。
