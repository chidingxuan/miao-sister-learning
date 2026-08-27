from pathlib import Path

from assignment_08_visualization import plot_weather


DATA_PATH = Path(__file__).with_name("TianQi.csv")


def test_plot_weather_creates_png_file(tmp_path):
    output_path = tmp_path / "weather.png"
    result = plot_weather(str(DATA_PATH), str(output_path))
    assert result == str(output_path)
    assert output_path.exists()
    assert output_path.stat().st_size > 0
