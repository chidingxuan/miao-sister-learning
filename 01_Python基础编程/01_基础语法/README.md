# 01 基础语法

## 目标

理解 `print`、变量、输入和格式化输出，能够把结构化数据拼成清晰的中文结果。

## 前置知识

无。使用 Python 解释器或 Notebook 运行示例即可。

## 学习顺序

1. 阅读 `print` 的参数和变量赋值示例。
2. 运行 `01_基础语法.ipynb`。
3. 完成 `assignment_01_basics.py` 的 `format_profile`。
4. 运行 `python -m pytest 01_基础语法/test_assignment_01_basics.py -q`，目标 2 项测试。

## 作业契约

### 你要完成什么

完成 `format_profile(name, age, score)`。这个函数的作用是把分散的个人信息整理成一条可以直接展示的介绍文字。

- `name`：姓名字符串；`age`：整数年龄；`score`：数字成绩。
- 返回值：一条字符串；函数负责返回，不在函数内 `print`。
- 调用示例：`format_profile("小🐱姐", 18, 96)` 应得到 `"小🐱姐今年18岁，成绩为96.0分。"`。
- 完成步骤：用 f-string 放入三个参数，并用 `{score:.1f}` 保留一位小数。
- 验收重点：文字、标点和小数位必须一致；不要写死示例数据。
