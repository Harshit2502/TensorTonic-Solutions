from collections import Counter
import numpy as np

def mean_median_mode(x):
    n = len(x)
    total = 0.0
    for value in x:
        total += value
    ordered = sorted(x)
    middle = n // 2
    if n % 2 == 1:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2
    mode = ordered[0]
    best_count = 0
    run_count = 0
    for index in range(n):
        if index > 0 and ordered[index] == ordered[index - 1]:
            run_count += 1
        else:
            run_count = 1
        if run_count > best_count:
            best_count = run_count
            mode = ordered[index]
    return {"mean": total / n, "median": float(median), "mode": float(mode)}
