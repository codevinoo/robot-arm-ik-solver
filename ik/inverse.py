import numpy as np
from ik.forward import fk_2link


def ik_2link_analytical(x: float, y: float, l1: float = 0.3, l2: float = 0.25) -> tuple[float, float]:
    d = np.clip((x**2 + y**2 - l1**2 - l2**2) / (2 * l1 * l2), -1, 1)
    theta2 = np.arccos(d)
    theta1 = np.arctan2(y, x) - np.arctan2(l2 * np.sin(theta2), l1 + l2 * np.cos(theta2))
    return float(theta1), float(theta2)


def ik_jacobian(target: tuple[float, float], l1: float = 0.3, l2: float = 0.25,
                max_iter: int = 100, tol: float = 1e-4) -> tuple[float, float]:
    theta = np.array([0.5, 0.5])
    for _ in range(max_iter):
        x, y = fk_2link(theta[0], theta[1], l1, l2)
        err = np.array([target[0] - x, target[1] - y])
        if np.linalg.norm(err) < tol:
            break
        J = np.array([
            [-l1 * np.sin(theta[0]) - l2 * np.sin(theta[0] + theta[1]),
             -l2 * np.sin(theta[0] + theta[1])],
            [l1 * np.cos(theta[0]) + l2 * np.cos(theta[0] + theta[1]),
             l2 * np.cos(theta[0] + theta[1])],
        ])
        theta += np.linalg.pinv(J) @ err
    return float(theta[0]), float(theta[1])
