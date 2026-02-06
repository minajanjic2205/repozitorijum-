import numpy as np


def lagrange_interpolation(x_points, y_points, x):

    x_points = np.array(x_points)
    y_points = np.array(y_points)
    
    n = len(x_points)
    
    if n < 2:
        raise ValueError("Potrebne su barem dve tacke")
    
    result = 0.0
    
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_points[j]) / (x_points[i] - x_points[j])
        
        result += y_points[i] * L_i
    
    return result


if __name__ == "__main__":
    x_points = [0, 1, 2, 3, 4]
    y_points = [0, 1, 4, 9, 16]  # y = x^2
    
    result = lagrange_interpolation(x_points, y_points, 1.5)
    print(f"Lagrange interpolacija x=1.5: {result}")
    print(f"Ocekivano (1.5^2): {1.5**2}")
    
    result = lagrange_interpolation(x_points, y_points, 2.5)
    print(f"Lagrange interpolacija x=2.5: {result}")
    print(f"Ocekivano (2.5^2): {2.5**2}")

