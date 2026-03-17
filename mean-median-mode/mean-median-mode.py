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
    mode = float(Counter(x).most_common(1)[0][0])

    return (mean, median, mode)