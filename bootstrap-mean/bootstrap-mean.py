import numpy as np

def bootstrap_mean(x: list, n_bootstrap: int = 1000, ci: float = 0.95, seed: int = 0) -> dict:
    """
    Returns a dictionary with bootstrap_mean, lower, and upper.
    """
    # Write code here
    import numpy as np

def bootstrap_mean(x, n_bootstrap=1000, ci=0.95, seed=0):
    def quantile(ordered, q):
        position = q * (len(ordered) - 1)
        low = int(position)
        high = min(low + 1, len(ordered) - 1)
        return ordered[low] + (ordered[high] - ordered[low]) * (position - low)

    rng = np.random.default_rng(seed)
    size = len(x)
    indices = rng.integers(0, size, size=(n_bootstrap, size))
    means = []
    for resample in indices:
        total = 0.0
        for index in resample:
            total += x[index]
        means.append(total / size)
    overall = 0.0
    for mean in means:
        overall += mean
    ordered = sorted(means)
    alpha = (1 - ci) / 2
    return {
        "bootstrap_mean": overall / n_bootstrap,
        "lower": quantile(ordered, alpha),
        "upper": quantile(ordered, 1 - alpha),
    }
