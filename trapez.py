import numpy as np


def f(x):
    return x * np.sin(x) + np.exp(-0.5 * x)


def trapez(a, b, n):
    dx = (b - a) / n
    x = np.linspace(a, b, n + 1)   # n+1 tačaka
    y = f(x)

    area = 0.0
    for i in range(n):
        area += (y[i] + y[i + 1]) / 2 * dx

    return area


# zadati parametri
a = 0
b = 4
n = 10

approx_area = trapez(a, b, n)
print("Trapezoidal approximation area:", approx_area)
