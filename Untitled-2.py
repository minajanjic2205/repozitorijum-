import matplotlib.pyplot as plt
import numpy as np

x = [0, 1, 2, 3, 4]
y = [1, 3, 4, 6, 2]

x2 = [1, 2, 3, 4, 5]
y2 = [2, 4, 6, 8, 10]

x3 = [0, 2, 4, 6, 8]
y3 = [1, 3, 5, 7, 9]

x4 = [1, 3, 5, 7, 9]
y4 = [9, 7, 5, 3, 1]

x5 = [0, 1, 2, 3, 4]
y5 = [0, 1, 4, 9, 16]

x6 = [2, 4, 6, 8, 10]
y6 = [1, 2, 3, 4, 5]

x7 = [0, 1, 2, 3, 4]
y7 = [5, 4, 3, 2, 1]

x8 = [1, 2, 3, 4, 5]
y8 = [3, 3, 4, 5, 5]

x9 = [0, 1, 2, 3, 4]
y9 = [2, 2, 3, 3, 4]

x10 = [5, 6, 7, 8, 9]
y10 = [1, 3, 5, 7, 9]

x11 = [0, 2, 4, 6, 8]
y11 = [8, 6, 4, 2, 0]

x12 = [1, 2, 3, 4, 5]
y12 = [1, 4, 9, 16, 25]

x13 = [3, 4, 5, 6, 7]
y13 = [0, 3, 4, 5, 5]

x14 = [0, 1, 2, 3, 4]
y14 = [1, 0, 1, 0, 1]

x15 = [2, 3, 4, 5, 6]
y15 = [4, 6, 8, 10, 12]



x.sort()
y.sort()
plt.scatter(x, y, color='pink') 
plt.plot(x, y, color='pink')   
plt.hist(x, y, color='red')       
plt.xlabel('x osa')
plt.ylabel('y osa')
plt.title('scatter plot')
import matplotlib.pyplot as plt

x1 = [0, 1, 2, 3, 4]
y1 = [1, 3, 4, 6, 2]
x1.sort(); y1.sort()
plt.scatter(x1, y1, color='pink')
plt.plot(x1, y1, color='pink')
plt.hist(x1, color='red')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 1'); plt.show()

x2 = [1, 2, 3, 4, 5]
y2 = [2, 4, 6, 8, 10]
x2.sort(); y2.sort()
plt.scatter(x2, y2, color='blue')
plt.plot(x2, y2, color='blue')
plt.hist(x2, color='orange')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 2'); plt.show()

x3 = [0, 2, 4, 6, 8]
y3 = [1, 3, 5, 7, 9]
x3.sort(); y3.sort()
plt.scatter(x3, y3, color='green')
plt.plot(x3, y3, color='green')
plt.hist(x3, color='purple')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 3'); plt.show()

x4 = [1, 3, 5, 7, 9]
y4 = [9, 7, 5, 3, 1]
x4.sort(); y4.sort()
plt.scatter(x4, y4, color='cyan')
plt.plot(x4, y4, color='cyan')
plt.hist(x4, color='gray')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 4'); plt.show()

x5 = [0, 1, 2, 3, 4]
y5 = [0, 1, 4, 9, 16]
x5.sort(); y5.sort()
plt.scatter(x5, y5, color='magenta')
plt.plot(x5, y5, color='magenta')
plt.hist(x5, color='brown')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 5'); plt.show()

x6 = [2, 4, 6, 8, 10]
y6 = [1, 2, 3, 4, 5]
x6.sort(); y6.sort()
plt.scatter(x6, y6, color='lime')
plt.plot(x6, y6, color='lime')
plt.hist(x6, color='navy')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 6'); plt.show()

x7 = [0, 1, 2, 3, 4]
y7 = [5, 4, 3, 2, 1]
x7.sort(); y7.sort()
plt.scatter(x7, y7, color='teal')
plt.plot(x7, y7, color='teal')
plt.hist(x7, color='gold')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 7'); plt.show()

x8 = [1, 2, 3, 4, 5]
y8 = [3, 3, 4, 5, 5]
x8.sort(); y8.sort()
plt.scatter(x8, y8, color='salmon')
plt.plot(x8, y8, color='salmon')
plt.hist(x8, color='black')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 8'); plt.show()

x9 = [0, 1, 2, 3, 4]
y9 = [2, 2, 3, 3, 4]
x9.sort(); y9.sort()
plt.scatter(x9, y9, color='olive')
plt.plot(x9, y9, color='olive')
plt.hist(x9, color='pink')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 9'); plt.show()

x10 = [5, 6, 7, 8, 9]
y10 = [1, 3, 5, 7, 9]
x10.sort(); y10.sort()
plt.scatter(x10, y10, color='indigo')
plt.plot(x10, y10, color='indigo')
plt.hist(x10, color='red')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 10'); plt.show()

x11 = [0, 2, 4, 6, 8]
y11 = [8, 6, 4, 2, 0]
x11.sort(); y11.sort()
plt.scatter(x11, y11, color='coral')
plt.plot(x11, y11, color='coral')
plt.hist(x11, color='gray')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 11'); plt.show()

x12 = [1, 2, 3, 4, 5]
y12 = [1, 4, 9, 16, 25]
x12.sort(); y12.sort()
plt.scatter(x12, y12, color='violet')
plt.plot(x12, y12, color='violet')
plt.hist(x12, color='green')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 12'); plt.show()

x13 = [3, 4, 5, 6, 7]
y13 = [0, 3, 4, 5, 5]
x13.sort(); y13.sort()
plt.scatter(x13, y13, color='dodgerblue')
plt.plot(x13, y13, color='dodgerblue')
plt.hist(x13, color='orange')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 13'); plt.show()

x14 = [0, 1, 2, 3, 4]
y14 = [1, 0, 1, 0, 1]
x14.sort(); y14.sort()
plt.scatter(x14, y14, color='darkred')
plt.plot(x14, y14, color='darkred')
plt.hist(x14, color='yellow')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 14'); plt.show()

x15 = [2, 3, 4, 5, 6]
y15 = [4, 6, 8, 10, 12]
x15.sort(); y15.sort()
plt.scatter(x15, y15, color='darkgreen')
plt.plot(x15, y15, color='darkgreen')
plt.hist(x15, color='blue')
plt.xlabel('x osa'); plt.ylabel('y osa'); plt.title('scatter plot 15'); plt.show()



plt.show()