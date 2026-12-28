import numpy as np

def percentiles(x: list, q: list) -> np.ndarray:
    """
    Returns a NumPy array of percentiles.
    """
    # Write code here
    ordered = sorted(x)
    result = []
    for percent in q:
        position = percent / 100.0 * (len(ordered) - 1)
        lower = math.floor(position)
        upper = math.ceil(position)
        weight = position - lower
        result.append(ordered[lower] * (1.0 - weight) + ordered[upper] * weight)
    return np.array(result, dtype=float)
        