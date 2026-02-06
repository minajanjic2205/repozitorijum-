import numpy as np

def f(x):
    return x * np.sin(x) + np.exp(-0.5 * x)

def right_rectangle(a, b, n):
    dx = (b - a) / n
    x = np.linspace(a + dx, b, n)  # desne tačke
    area = np.sum(f(x) * dx)
    return area

# zadati parametri
a = 0
b = 4
n = 10

approx_area = right_rectangle(a, b, n)
print("Right rectangle approximation area:", approx_area)
