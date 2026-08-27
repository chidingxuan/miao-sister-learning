# 07 Pandas 数据分析

## 目标

使用 DataFrame 读取天气 CSV，清理带 `℃` 后缀的温度列，并计算平均最高温、最低最高温和平均空气质量指数。

## 前置知识

已完成第6课，能够理解数组中的数值运算；已安装 Pandas 及其 Excel 读写依赖。

## 学习顺序

1. 先阅读 Pandas 的 Series 和 DataFrame 说明。
2. 运行 `07_Pandas数据分析.ipynb`，观察 Series、DataFrame、温度清理、`loc` 筛选和统计。
3. 使用同目录的 `TianQi.csv` 完成统计摘要。
4. 运行 `python -m pytest 07_Pandas数据分析/test_assignment_07_pandas.py -q`，目标 1 项测试。

## 作业契约

**允许修改**：只修改 `assignment_07_pandas.py` 中 `weather_summary` 的函数体；不要修改 CSV、函数接口或测试。输入文件必须含 `bWendu` 和 `aqi` 列；本作业使用提供的完整本地数据，不要求额外处理缺失列或缺失值。

### 你要完成什么

完成 `weather_summary(csv_path)`。它把一份天气 CSV 从“带单位、暂时不能直接计算的表格”清理成三个可用统计结果。

- `csv_path`：CSV 文件路径；用 `pd.read_csv(csv_path)` 读取，不要写死文件名。
- `bWendu` 是带 `℃` 的白天最高温文本；先去掉单位，再转换为 `float`。
- 返回字典：`average_high` 是平均最高温，`lowest_high` 是所有最高温中的最低值，`average_aqi` 是平均空气质量指数。
- 完成步骤：读取 → 查看列 → 清理 `bWendu` → 调用 `mean()`/`min()` → 创建字典 → 返回。
- 验收重点：三个结果都是数字；函数使用传入路径，不依赖当前固定文件名。
