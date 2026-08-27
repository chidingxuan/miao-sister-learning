from pathlib import Path

from assignment_07_pandas import weather_summary


DATA_PATH = Path(__file__).with_name("TianQi.csv")


def test_weather_summary_returns_clean_numeric_statistics():
    result = weather_summary(str(DATA_PATH))
    assert set(result) == {"average_high", "lowest_high", "average_aqi"}
    assert all(isinstance(value, (int, float)) for value in result.values())
    assert result["lowest_high"] == -5
    assert abs(result["average_high"] - 19.157990867579908) < 1e-6
    assert abs(result["average_aqi"] - 79.93698630136986) < 1e-6
