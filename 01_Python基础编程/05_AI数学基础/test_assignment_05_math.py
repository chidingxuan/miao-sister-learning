from assignment_05_math import gradient_descent, linear_forward


def test_gradient_descent_moves_parameter_towards_target():
    result = gradient_descent(5.0, 3.0, 0.1, 100)
    assert abs(result - 3.0) < 0.001


def test_linear_forward_combines_features_weights_and_bias():
    assert linear_forward([1, 2], [0.1, 0.2], 0.5) == 1.0


def test_gradient_descent_with_zero_steps_keeps_initial_value():
    assert gradient_descent(5.0, 3.0, 0.1, 0) == 5.0
