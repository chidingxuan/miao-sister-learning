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

**允许修改**：只修改 `assignment_08_visualization.py` 中 `plot_weather` 的函数体；不要修改数据或测试。输入 CSV 必须含 `ymd` 和 `bWendu`；输出路径由调用者提供。生成的文件必须是可读取、尺寸合理的 PNG 图像。

### 你要完成什么

完成 `plot_weather(csv_path, output_path)`。它把天气表中的日期和白天最高温画成折线图，并真正保存为一张 PNG，供报告或网页使用。

- `csv_path`：输入天气 CSV 的路径；`output_path`：调用者指定的图片保存路径。
- 读取数据后，将 `bWendu` 中的 `℃` 去掉并转成数字；横轴使用 `ymd`，纵轴使用清理后的 `bWendu`。
- 创建 `figure` 和 `axis`，绘制折线，设置标题、横轴和纵轴标签，调用 `savefig(output_path)`，最后 `close(figure)`。
- 返回值必须是 `output_path`，让调用者知道图片保存在哪里。
- 验收重点：生成的是可读取的有效图片；不能只返回路径而没有保存文件，也不要依赖 `plt.show()`。
