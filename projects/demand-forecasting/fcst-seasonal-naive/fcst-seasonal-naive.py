def seasonal_naive(history: list[float], season: int, horizon: int) -> list[float]:
    """
    Returns the next horizon values, each copied from the last observed value at the same point of the season.
    """
    n = len(history)
    return [history[n - season + step % season] for step in range(horizon)]