import numpy as np

def mse(org, calc):
    n=len(org)
    suma=0
    for i in range(n):
        razlika = org[i] - calc[i]
        suma += razlika ** 2
    return suma/n

x=[1,2,3,4,5]
y=[2.3,3.1,3.9,4.7,5.5]

koef = np.polyfit(x, y, 1)
print(koef)

poly_func = np.poly1d(koef)
y_calc = poly_func(x)

mse_value = mse(y, y_calc)
print(mse_value)