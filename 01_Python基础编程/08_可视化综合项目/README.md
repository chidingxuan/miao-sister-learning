# 08 可视化综合项目

## 目标

把前一课的数据清洗能力和 Matplotlib 绘图结合起来，生成一张天气趋势图，并保存为 PNG 文件。

## 前置知识

已完成第7课，能够读取并清理天气表格；已安装 Matplotlib、Seaborn 和 Pandas。

## 学习顺序

1. 运行 `08_可视化综合项目.ipynb`。
2. 对比折线图、柱状图和热力图适合表达的关系。
3. 完成 `plot_weather`，不要调用 `plt.show()` 依赖桌面窗口。
4. 运行 `python -m pytest 08_可视化综合项目/test_assignment_08_visualization.py -q`，目标 1 项测试。

## 作业契约

`plot_weather(csv_path: str, output_path: str) -> str` 读取天气 CSV，绘制日期与白天温度折线图，将图片保存到 `output_path`，并返回该路径。函数应使用无界面后端，适合自动测试和服务器环境。
