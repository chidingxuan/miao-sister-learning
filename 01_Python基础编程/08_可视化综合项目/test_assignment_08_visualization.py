from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from assignment_08_visualization import plot_weather


DATA_PATH = Path(__file__).with_name("TianQi.csv")


def test_plot_weather_creates_png_file(tmp_path):
    output_path = tmp_path / "weather.png"
    result = plot_weather(str(DATA_PATH), str(output_path))
    assert result == str(output_path)
    assert output_path.exists()
    assert output_path.stat().st_size > 0
    image = plt.imread(output_path)
    assert image.ndim in (2, 3)
    assert min(image.shape[:2]) >= 10
