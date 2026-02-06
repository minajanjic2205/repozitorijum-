import wmi
from datetime import datetime
import pandas as pd
import time

rows = []
duration = 60
delay = 1
start = time.time()

w = wmi.WMI(namespace="root\\OpenHardwareMonitor")
sensors = w.Sensor()

while time.time() - start < duration:
    for sensor in sensors:
        if sensor.SensorType == u'Temperature' and 'CPU Package' in sensor.Name:
            t = datetime.now()
            cpu_temp = sensor.Value
            rows.append({"Time": t, "Temp": cpu_temp})

df = pd.DataFrame(rows, columns=["Time", "Temp"])
df.to_csv("temps.csv", index = False)

