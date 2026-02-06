import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# učitavanje CSV
df = pd.read_csv("lolic.csv")  

x = df["day"].values
y = df["kWh"].values

# fitujemo linearni polinom (deg = 1)
deg = 1
coeffs = np.polyfit(x, y, deg)
poly = np.poly1d(coeffs)

# predikcija na originalnim tačkama
y_pred = poly(x)

# funkcija za MSE
def mse(y_true, y_pred):
    y_true = np.array(y_true)
    y_pred = np.array(y_pred)
    return np.mean((y_true - y_pred) ** 2)

# MSE za originalne tačke
error_original = mse(y, y_pred)
print("Koeficijenti polinoma (y = m*x + b):", coeffs)
print("MSE na originalnim tačkama:", error_original)

# --- NOVO: tačke između prve i poslednje ---
x_new = np.linspace(x.min(), x.max(), 200)  # 200 tačaka između min i max

# predikcija na novim tačkama
y_new_pred = poly(x_new)

# sada MSE: upoređujemo sa "stvarnom" funkcijom - interpolacija originala
# jer za x_new nemamo stvarnu merenje, možemo aproksimirati y_true pomoću linearne interpolacije originalnih tačaka
y_new_true = np.interp(x_new, x, y)  # linearnom interpolacijom između originalnih tačaka

error_new = mse(y_new_true, y_new_pred)
print("MSE na tačkama između prve i poslednje:", error_new)

# grafički prikaz
plt.scatter(x, y, label="original data")
plt.plot(x_new, y_new_pred, color='red', label="fitted line")
plt.xlabel("Day")
plt.ylabel("kWh")
plt.legend()
plt.show()
