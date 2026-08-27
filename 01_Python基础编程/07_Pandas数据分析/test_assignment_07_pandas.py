from pathlib import Path

from assignment_07_pandas import weather_summary


DATA_PATH = Path(__file__).with_name("TianQi.csv")


def test_weather_summary_returns_clean_numeric_statistics():
    result = weather_summary(str(DATA_PATH))
    assert set(result) == {"average_high", "lowest_high", "average_aqi"}
    assert result["lowest_high"] == -5
    assert result["average_high"] > 0
    assert result["average_aqi"] > 0
