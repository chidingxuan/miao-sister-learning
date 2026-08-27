from assignment_03_control import factorial, multiplication_rows


def test_multiplication_rows_builds_lower_triangle():
    assert multiplication_rows(3) == ["1x1=1", "1x2=2 2x2=4", "1x3=3 2x3=6 3x3=9"]


def test_factorial_uses_recursive_or_iterative_algorithm_result():
    assert factorial(0) == 1
    assert factorial(5) == 120
