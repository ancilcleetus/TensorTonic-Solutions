def seasonal_naive(history: list[float], season: int, horizon: int) -> list[float]:
    """
    Returns the next horizon values, each copied from the last observed value at the same point of the season.
    """
    next_horizon_values = []
    for h in range(1, horizon+1):
        k = (h-1) // season
        index = h - season * (k+1) - 1
        last_observed_h = history[index]
        next_horizon_values.append(last_observed_h)
    return next_horizon_values