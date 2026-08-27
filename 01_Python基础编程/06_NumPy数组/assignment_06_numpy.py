import numpy as np


def normalize_rows(values: np.ndarray) -> np.ndarray:
    """把二维数组的每一行转换成“这一行各项所占比例”。

    每个元素除以所在行的总和，因此结果中每行之和应接近 1。
    示例：[[1, 1], [1, 3]] 变为 [[0.5, 0.5], [0.25, 0.75]]。
    必须返回新数组，不能修改 values。
    """
    # TODO：计算每行总和并保留二维形状，再利用广播做除法。
    raise NotImplementedError
