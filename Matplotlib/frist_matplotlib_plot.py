import matplotlib.pyplot as plt
import numpy as np

x_values = [1,2,3,4,5]
y_values = [2,4,6,8,10]

plt.plot(x_values,y_values)

plt.xlabel("x axis values")
plt.ylabel("y axis values")
plt.title("my first matplotlib plot")

plt.plot(x_values, y_values,color = "green",marker="o")

plt.grid()
plt.show()