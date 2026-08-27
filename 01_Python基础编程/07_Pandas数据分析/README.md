# 07 Pandas 数据分析

## 目标

使用 DataFrame 读取天气 CSV，清理带 `℃` 后缀的温度列，并计算平均最高温、最低最高温和平均空气质量指数。

## 前置知识

已完成第6课，能够理解数组中的数值运算；已安装 Pandas 及其 Excel 读写依赖。

## 学习顺序

1. 先阅读 Pandas 的 Series 和 DataFrame 说明。
2. 运行 `07_Pandas数据分析.ipynb`，观察 `loc`、`iloc`、`describe` 和缺失值处理。
3. 使用同目录的 `TianQi.csv` 完成统计摘要。
4. 运行 `python -m pytest 07_Pandas数据分析/test_assignment_07_pandas.py -q`，目标 1 项测试。

## 作业契约

`weather_summary(csv_path: str) -> dict[str, float]` 读取 CSV，去掉最高温和最低温中的 `℃`，返回 `average_high`、`lowest_high`、`average_aqi` 三个数值键。
