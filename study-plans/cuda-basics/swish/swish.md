# Swish

Swish uses the sigmoid of an input to control how much of that input passes through a neural network layer. The version in this exercise is also called the **Sigmoid Linear Unit**, or **SiLU**.

## How sigmoid acts as a gate

A **gate** is a multiplier that controls the strength of a signal. Swish gives the same input two roles. It supplies the signal itself and determines the value of the gate.

$$
\operatorname{Swish}(x)=x\,\sigma(x)
$$

Here $\sigma(x)$ is the sigmoid of the input $x$. For an input of 2, sigmoid gives about 0.88. Multiplying by the original input gives about 1.76. The gate stays between zero and one, but the output can exceed one.

| Input | Sigmoid gate | Swish output |
|---|---|---|
| −3 | 0.0474 | −0.1423 |
| −1 | 0.2689 | −0.2689 |
| 0 | 0.5000 | 0 |
| 1 | 0.7311 | 0.7311 |
| 3 | 0.9526 | 2.8577 |

## Why the curve dips below zero

As the input rises from −3 to −1, the gate opens enough that the output becomes more negative. As the input rises from −1 to zero, the output returns to zero. This change of direction makes Swish **non-monotonic**.

GELU also has a dip on the negative side. The difference is in the gate. At −1, the Gaussian gate in GELU passes about 16% of the input, while the sigmoid gate in Swish passes about 27%.

## How much data moves through memory

A separate sigmoid operation could store a whole vector of gate values in GPU memory for a later multiplication. That would require writing the intermediate vector and reading it back.

Each gate is used only by the corresponding input. Computing both parts together lets a thread use the gate locally, avoiding that extra trip through global memory. Combining operations this way is called **kernel fusion**.