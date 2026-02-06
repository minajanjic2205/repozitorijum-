import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("lolic.csv")  

x = df["day"].values
y = df["kWh"].values


deg = 1  
coeffs = np.polyfit(x, y, deg)
poly = np.poly1d(coeffs)

y_pred = poly(x)

def mse(y_true, y_pred):
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    return np.mean((y_true - y_pred) ** 2)

error = mse(y, y_pred)
print("Koeficijenti polinoma (y = m*x + b):", coeffs)
print("MSE:", error)

x_new = np.linspace(x.min(), x.max(), 200)
plt.scatter(x, y, label="original data")
plt.plot(x_new, poly(x_new), color='red', label="fitted line")
plt.xlabel("Day")
plt.ylabel("kWh")
plt.legend()
plt.show()