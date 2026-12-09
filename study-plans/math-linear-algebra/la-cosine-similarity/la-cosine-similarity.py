import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a float.
    """
    a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    l2_a, l2_b = np.linalg.norm(a, ord=2), np.linalg.norm(b, ord=2)
    if l2_a == 0.0 or l2_b == 0.0:
        return 0.0
    return float(np.dot(a, b) / (l2_a * l2_b))