import numpy as np

from assignment_06_numpy import normalize_rows


def test_normalize_rows_uses_row_sums():
    values = np.array([[1.0, 1.0], [1.0, 3.0]])
    result = normalize_rows(values)
    assert np.allclose(result, [[0.5, 0.5], [0.25, 0.75]])


def test_normalize_rows_does_not_modify_input():
    values = np.array([[2.0, 2.0]])
    normalize_rows(values)
    assert np.array_equal(values, [[2.0, 2.0]])


def test_normalize_rows_preserves_shape_and_makes_row_sums_one():
    values = np.array([[2.0, 3.0, 5.0], [1.0, 1.0, 2.0]])
    result = normalize_rows(values)
    assert result.shape == values.shape
    assert np.allclose(result.sum(axis=1), [1.0, 1.0])
