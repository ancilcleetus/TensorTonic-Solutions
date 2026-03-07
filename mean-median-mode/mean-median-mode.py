import numpy as np
from collections import Counter

def mean_median_mode(x):
    """
    Compute mean, median, and mode.
    """
    if not isinstance(x, np.ndarray):
        x = np.asarray(x)
    n_elements = x.size
    x.sort()  # Sort in ascending order
    if n_elements == 1:
        mean = float(x[0])
        median = float(x[0])
        mode = float(x[0])
    elif n_elements > 1:
        mean = x.sum()/n_elements
        
        if n_elements % 2 == 1:
            median = float(x[n_elements // 2])
        elif n_elements % 2 == 0:
            median = (x[(n_elements-1) // 2] + x[n_elements // 2])/2
        
        # 

        element_counts = {}
        for idx in range(0, n_elements):
            element = x[idx]
            element_counts[element] = element_counts.get(element, 0) + 1

        max_count = 0
        for element in element_counts:
            element_count = element_counts[element]
            if element_count > max_count:
                mode = float(element)
                max_count = element_count

    return (mean, median, mode)