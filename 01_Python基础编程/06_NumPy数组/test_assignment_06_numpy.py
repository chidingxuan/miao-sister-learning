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
