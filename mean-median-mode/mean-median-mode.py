import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and mode.
    """
    if not isinstance(x, np.ndarray):
        x = np.asarray(x)

    mean = np.mean(x)
    median = np.median(x)

    counts = Counter(x)
    max_count = max(counts.values())
    mode = min([k for k, v in counts.items() if v == max_count])

    return (mean, median, mode)