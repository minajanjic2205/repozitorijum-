import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv(
    "date.csv",
    sep=",",
    skip_blank_lines=True
)


df.columns = df.columns.str.strip()


df = df.dropna(subset=["Date"])


df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

t0 = df["Date"].min()
t = (df["Date"] - t0).dt.days.to_numpy()
amount = df["Amount"].to_numpy()

def linear_interpolation(t_known, y_known, t_new):
    y_log = np.log(y_known)
    y_new = np.zeros_like(t_new)

    for j, tj in enumerate(t_new):
        for i in range(len(t_known) - 1):
            if t_known[i] <= tj <= t_known[i + 1]:
                t1, t2 = t_known[i], t_known[i + 1]
                y1, y2 = y_log[i], y_log[i + 1]

                y_new[j] = np.exp(
                    y1 + (tj - t1) * (y2 - y1) / (t2 - t1)
                )
                break

    return y_new


t_new = np.linspace(t.min(), t.max(), 500)
amount_interp = linear_interpolation(t, amount, t_new)

date_interp = t0 + pd.to_timedelta(t_new, unit="D")


plt.figure(figsize=(10, 6))
plt.scatter(df["Date"], df["Amount"], label="Original data")
plt.plot(date_interp, amount_interp, label="Log-linear interpolation")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.title("Log-linearna interpolacija Amount u odnosu na vreme")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
