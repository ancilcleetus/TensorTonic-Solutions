import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """
    v = np.asarray(v, dtype=np.float64)
    abs_v = np.abs(v)
    l1_v = np.sum(abs_v)
    l2_v = np.sqrt(np.sum(v ** 2))
    linf_v = np.max(abs_v)

    return l1_v, l2_v, linf_v