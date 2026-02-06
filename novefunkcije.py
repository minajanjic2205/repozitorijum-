import numpy as np

# interval i broj podela
a, b = 0, 4
n = 10
h = (b - a) / n

# definicije funkcija
functions = {
    "x^2 + 1": lambda x: x**2 + 1,
    "sin(3x) + 2": lambda x: np.sin(3*x) + 2,
    "1 + 0.3cos(x)": lambda x: 1 + 0.3*np.cos(x),
    "x^3 + 1": lambda x: x**3 + 1,
    "x sin(x) + x + 1": lambda x: x*np.sin(x) + x + 1
}

def left_rectangle(f):
    return h * sum(f(a + i*h) for i in range(n))

def right_rectangle(f):
    return h * sum(f(a + i*h) for i in range(1, n+1))

def trapezoidal(f):
    s = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        s += f(a + i*h)
    return h * s

def midpoint(f):
    return h * sum(f(a + (i + 0.5)*h) for i in range(n))

# racunanje
for name, f in functions.items():
    L = left_rectangle(f)
    R = right_rectangle(f)
    T = trapezoidal(f)
    M = midpoint(f)

    print(f"\nFunkcija: {name}")
    print(f"Levi        = {L}")
    print(f"Desni       = {R}")
    print(f"Trapez      = {T}")
    print(f"Srednji     = {M}")

    print("Apsolutne razlike:")
    print(f"|L - R| = {abs(L - R)}")
    print(f"|L - T| = {abs(L - T)}")
    print(f"|L - M| = {abs(L - M)}")
