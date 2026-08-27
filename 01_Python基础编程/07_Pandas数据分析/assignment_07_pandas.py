import pandas as pd


def weather_summary(csv_path: str) -> dict[str, float]:
    """读取天气 CSV，把带单位的温度清理成数字并生成摘要。

    csv_path 是数据文件路径；返回字典包含 average_high（平均最高温）、
    lowest_high（最低的最高温）和 average_aqi（平均 AQI）。
    """
    # TODO：read_csv → 去掉 bWendu 的 ℃ → 转 float → 计算三项统计。
    raise NotImplementedError
