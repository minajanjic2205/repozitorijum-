import numpy as np


def divided_differences(x_points, y_points):
    """
    Racuna tabelu podeljenih razlika
    """
    x_points = np.array(x_points, dtype=float)
    y_points = np.array(y_points, dtype=float)

    n = len(x_points)
    coef = np.copy(y_points)

    for j in range(1, n):
        coef[j:n] = (coef[j:n] - coef[j-1:n-1]) / (x_points[j:n] - x_points[0:n-j])

    return coef


def newton_interpolation(x_points, y_points, x):
    """
    Njutnov interpolacioni polinom
    """
    x_points = np.array(x_points, dtype=float)

    if len(x_points) < 2:
        raise ValueError("Potrebne su barem dve tacke")

    coef = divided_differences(x_points, y_points)

    n = len(coef)
    result = coef[0]
    product = 1.0

    for i in range(1, n):
        product *= (x - x_points[i-1])
        result += coef[i] * product

    return result


if __name__ == "__main__":
    x_points = [0, 1, 2, 3, 4]
    y_points = [0, 1, 4, 9, 16]  # y = x^2

    result = newton_interpolation(x_points, y_points, 1.5)
    print(f"Newton interpolacija x=1.5: {result}")
    print(f"Ocekivano (1.5^2): {1.5**2}")

    result = newton_interpolation(x_points, y_points, 2.5)
    print(f"Newton interpolacija x=2.5: {result}")
    print(f"Ocekivano (2.5^2): {2.5**2}")
