# 05 AI 数学基础

## 目标

用 Python 表达导数近似、梯度下降和线性模型前向计算，理解参数如何沿着损失下降的方向更新。

## 前置知识

已完成第4课，能够使用函数和对象组织计算；本课首次引入 NumPy 数组和梯度概念。

## 学习顺序

1. 运行 `05_AI数学基础.ipynb`。
2. 手算一次 `y=(w-3)^2` 的梯度。
3. 完成梯度下降和二维线性前向计算。
4. 运行 `python -m pytest 05_AI数学基础/test_assignment_05_math.py -q`，目标 2 项测试。

## 作业契约

`gradient_descent(initial, target, learning_rate, steps) -> float` 从 `initial` 开始，使参数逼近 `target`；`linear_forward(features, weights, bias) -> float` 计算特征与权重的点积再加偏置。
