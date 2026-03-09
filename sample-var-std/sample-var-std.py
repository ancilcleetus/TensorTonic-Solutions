import numpy as np

def sample_var_std(x):
    """
    Compute sample variance and standard deviation.
    """
    if not isinstance(x, np.ndarray):
        x = np.asarray(x)

    n = x.size
    x_bar = x.sum()/n
    squared_sum = 0
    for element in x:
        squared_sum = squared_sum + (element - x_bar)**2
    variance = squared_sum / (n-1)
    std_dev = variance**0.5

    return variance, std_dev