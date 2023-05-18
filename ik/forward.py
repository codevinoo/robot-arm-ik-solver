import numpy as np


def fk_2link(theta1: float, theta2: float, l1: float = 0.3, l2: float = 0.25) -> tuple[float, float]:
    x = l1 * np.cos(theta1) + l2 * np.cos(theta1 + theta2)
    y = l1 * np.sin(theta1) + l2 * np.sin(theta1 + theta2)
    return float(x), float(y)
