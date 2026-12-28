## Percentiles locate a value in an ordered sample

A median describes the middle of a sample. A percentile lets you ask the same kind of question at any point along the ordered values. For example, a latency report often includes the 95th percentile because a typical response time can hide slow requests.

Different conventions assign slightly different positions to percentiles in a finite sample. This exercise uses **linear interpolation** with the endpoints at the minimum and maximum.

## Count the intervals

Consider five sorted observations, 10, 14, 22, 30 and 50. They occupy positions 0 through 4, leaving four intervals. The 25th percentile lies one interval from the start, at 14. The 75th lies three intervals from the start, at 30.

In general the position for percentile $q$ among $n$ observations is

$$
r = \frac{q}{100}(n-1).
$$

The endpoints $q=0$ and $q=100$ land on actual observations, even when the sample has only one value.

## Between observations

For the same five observations, the 40th percentile falls at position $0.4 \times 4=1.6$. That is 60% of the way from 14 to 22.

$$
14 + 0.6(22-14) = 18.8
$$

An interpolated percentile can be absent from the original data. If both neighbors have the same value, the entire interval takes that value.

## Reading a set of requests

The data has one sorted order, but each requested percentile has its own place in the answer. A report asking for the 90th percentile before the median expects the high-end value first. Repeating a request repeats its result.