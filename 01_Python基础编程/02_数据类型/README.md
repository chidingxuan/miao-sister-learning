# 02 数据类型

## 目标

区分数字、字符串、列表、元组、集合和字典，并选择合适的数据结构保存成绩数据。

## 前置知识

已完成第1课，能够创建变量、运行表达式并使用 `print` 查看结果。

## 学习顺序

1. 运行 `02_数据类型.ipynb`，观察索引、切片和增删改查。
2. 思考列表与字典分别适合保存什么信息。
3. 完成 `summarize_scores`。
4. 运行 `python -m pytest 02_数据类型/test_assignment_02_types.py -q`，目标 2 项测试。

## 作业契约

`summarize_scores(scores: list[float]) -> dict[str, float]` 返回包含 `count`、`average`、`highest` 三个键的字典。平均分使用真实数值，不在函数中转成字符串。
