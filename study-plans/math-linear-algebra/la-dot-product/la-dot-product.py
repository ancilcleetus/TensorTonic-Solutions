import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    # x, y = np.array(x), np.array(y)
    # return (x * y).sum()
    return np.dot(x, y)