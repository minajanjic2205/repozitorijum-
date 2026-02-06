import pandas as pd
import math

from greske import apsolutna_greska, relativna_greska
from loglin import linear_interpolate, loglinear_interpolate



df = pd.read_csv("novi.csv")


x_old = list(range(len(df)))
y_old = df["compound_interest"].tolist()


x_new = [(x_old[i] + x_old[i + 1]) / 2 for i in range(len(x_old) - 1)]


y_linear = linear_interpolate(x_new, x_old, y_old)
y_loglinear = loglinear_interpolate(x_new, x_old, y_old)

print("REZULTATI GRESAKA (tačke između merenja)\n")

for i, x in enumerate(x_new):
    prava_vrednost = (y_old[i] + y_old[i + 1]) / 2

    lin = y_linear[i]
    loglin = y_loglinear[i]

    abs_lin = apsolutna_greska(lin, loglin)
    rel_lin = relativna_greska(lin, loglin)

   

    

    print(f"  Log-linearna interpolacija:")
    print(f"    Apsolutna greška = {abs_lin}")
    print(f"    Relativna greška = {rel_lin}")
    print()
