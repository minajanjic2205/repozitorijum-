import matplotlib.pyplot as plt
x=[0,1,2,3,4]
y=[2,3,4,5,6]
x.sort()
y.sort()
def interpolacija(x1, y1, x2, y2, x):
  
    y = y1 + (x - x1) * (y2 - y1) / (x2 - x1)
    return y

x1, y1 = 1, 2
x2, y2 = 4, 8
x = 2.5

y = interpolacija(x1, y1, x2, y2, x)
print(f"Interpolirana vrednost y za x={x} je {y}")

def log_interpolacija(x1, y1, x2, y2, x)
    y=y1*(y2/y1)**((x-x1)/)
    
