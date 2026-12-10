import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    """
    Returns the float64 outer-product matrix.
    """
    u, v = np.asarray(u, dtype=np.float64), np.asarray(v, dtype=np.float64)
    # Reshape u into a column vector of shape (m, 1)
    u = u.reshape(-1, 1)  # also we can use u[:, None]
    return u * v