import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a float.
    """
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    l2_a, l2_b = np.sqrt(np.dot(a, a)), np.sqrt(np.dot(b, b))
    if l2_a == 0.0 or l2_b == 0.0:
        return 0.0
    return np.dot(a, b) / (l2_a * l2_b)