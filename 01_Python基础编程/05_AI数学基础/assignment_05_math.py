def gradient_descent(
    initial: float,
    target: float,
    learning_rate: float,
    steps: int,
) -> float:
    """反复更新一个参数，让它逐步靠近目标值。

    initial 是起点，target 是目标，learning_rate 控制每步大小，steps 是更新次数。
    每一步使用梯度 2*(当前值-target)，最后返回更新后的参数。
    """
    # TODO：循环 steps 次，每次计算梯度并沿负梯度方向更新。
    raise NotImplementedError


def linear_forward(features: list[float], weights: list[float], bias: float) -> float:
    """完成线性模型的一次预测：对应元素相乘后求和，再加偏置。

    示例：[1, 2] 与 [0.1, 0.2] 的点积是 0.5，再加 bias=0.5 得 1.0。
    """
    # TODO：计算 features 与 weights 的点积，再加 bias。
    raise NotImplementedError
