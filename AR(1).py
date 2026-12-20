import numpy as np
import matplotlib.pyplot as plt

def ar_1(phi, n):
    epsilon = np.random.normal(0, 1, n)
    Y = np.zeros(n)
    Y[0] = epsilon[0]
    for i in range(1, n):
        Y[i] = epsilon[i] + phi * Y[i-1]
    return Y

y = ar_1(1.1, 60)
plt.plot(y, marker='o')
plt.axhline(y=0, color='black', linewidth=0.8, linestyle='--')



'''
Y = ar_1(-0.3, 60)

fig, axes = plt.subplots(1, 2)
axes[0].scatter(Y[:-1], Y[1:])
axes[0].set_title('Scatterplot of AR(1) at lag 1')
x_0 = Y[:-1]
y_0 = Y[1:]
slope_0, intersect_0 = np.polyfit(x_0, y_0, 1)
axes[0].plot(x_0, slope_0 * x_0 + intersect_0, color='red')
x_1 = Y[:-2]
y_1 = Y[2:]
axes[1].scatter(x_1, y_1)
axes[1].set_title('Scatterplot of AR(1) at lag 2')
slope_1, intersect_1 = np.polyfit(x_1, y_1, 1)
axes[1].plot(x_1, slope_1 * x_1 + intersect_1, color='red')
'''

plt.show()