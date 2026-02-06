import pandas as pd
import matplotlib.pyplot as plt

# 1. Učitavanje CSV fajla
df = pd.read_csv('sample.csv')

# 2. Pretvaranje timestamp u datetime tip i sortiranje
df['timestamp'] = pd.to_datetime(df['timestamp'])
df_sorted = df.sort_values(by='timestamp')

# 3. Ispis sortiranog CSV-a
print("CSV sortiran po vremenu:")
print(df_sorted.to_string(index=False))

# 4. Plotovanje CPU i weather temperature u zavisnosti od vremena
plt.figure(figsize=(12,6))
plt.plot(df_sorted['timestamp'], df_sorted['cpu_temperature'], label='CPU Temperature', color='red', marker='o')
plt.plot(df_sorted['timestamp'], df_sorted['weather_temperature'], label='Weather Temperature', color='blue', marker='x')
plt.xlabel('Timestamp')
plt.ylabel('Temperature (°C)')
plt.title('CPU i Weather Temperature kroz vreme')
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()


