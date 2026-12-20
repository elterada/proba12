import numpy as np
import matplotlib.pyplot as plt

def ma_1(theta, n):
    epsilon = np.random.normal(0, 1, n)
    Y = np.zeros(n)
    Y[0] = epsilon[0]
    for i in range(1, n):
        Y[i] = epsilon[i] + theta * epsilon[i-1]

    return Y

def acr(theta):
    return theta / (1+theta**2)

grid = np.linspace(-1, 1, 1000)
Y = ma_1(-0.9, 120)

x_1 = Y[:-1]
y_1 = Y[1:]
x_2 = Y[:-2]
y_2 = Y[2:]

slope_1, intercept_1 = np.polyfit(x_1, y_1, 1)
slope_2, intercept_2 = np.polyfit(x_2, y_2, 1)

'''''
fig, axes = plt.subplots(2, 2, figsize=(7, 3))
axes[0,0].plot(grid, acr(grid))
axes[0,0].set_title('Lag 1 ACR of MA(1) for different theta')
axes[0,1].plot(Y)
axes[0,1].set_title('MA(1) process with theta=0.9')
axes[1,0].scatter(Y[:-1], Y[1:])
axes[1,0].plot(x_1, slope_1 * x_1 + intercept_1, color='red')
axes[1,0].set_title('Scatterplot Y_t-1 vs Y_t')
axes[1,1].scatter(Y[:-2], Y[2:])
axes[1,1].set_title('Scatterplot Y_t-2 vs Y_t')
axes[1,1].plot(x_2, slope_2 * x_2 + intercept_2, color='red')
'''


fig, axes = plt.subplots(1, 2, figsize=(7,3))
axes[0].plot(ma_1(0.9, 120))
axes[0].set_title('MA(1) prcess with theta = 0.9')
axes[1].plot(ma_1(-0.9, 120))
axes[1].set_title('MA(1) process with theta = -0.9')


plt.show()


