# 05 AI 数学基础

## 目标

用 Python 表达导数近似、梯度下降和线性模型前向计算，理解参数如何沿着损失下降的方向更新。

## 前置知识

已完成第4课，能够使用函数和对象组织计算；本课首次引入 NumPy 数组和梯度概念。

## 学习顺序

1. 运行 `05_AI数学基础.ipynb`。
2. 手算一次 `y=(w-3)^2` 的梯度。
3. 完成梯度下降和二维线性前向计算。
4. 运行 `python -m pytest 05_AI数学基础/test_assignment_05_math.py -q`，目标 3 项测试。

## 作业契约

**允许修改**：只修改 `assignment_05_math.py` 中两个函数的函数体；不要修改接口或测试。数值参数使用 `int` 或 `float`，`steps` 是非负整数；`steps=0` 时应直接返回初始值。

### 作业一：让参数靠近目标

完成 `gradient_descent(initial, target, learning_rate, steps)`。它模拟模型训练：从初始参数开始，按梯度方向反复调整，最后返回更新后的参数。

- `initial` 是起点，`target` 是希望靠近的值，`learning_rate` 是每步大小，`steps` 是更新次数。
- 每一步计算 `gradient = 2 * (current - target)`，再执行 `current = current - learning_rate * gradient`。
- 示例：从 5.0 向 3.0 更新，合适步长下结果应越来越接近 3.0。

### 作业二：完成一次线性预测

完成 `linear_forward(features, weights, bias)`，计算“对应元素相乘后求和，再加偏置”。

- 示例：`features=[1,2]`、`weights=[0.1,0.2]`、`bias=0.5`，返回 `1.0`。
- 验收重点：按参数进行计算并返回数字，不打印结果、不写死答案。
