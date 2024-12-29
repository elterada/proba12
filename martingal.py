import numpy as np
import matplotlib.pyplot as plt

import random


n = int(input("n = "))

s = np.zeros(n)

for i in range(1, n):
    y = np.random.choice([-1, 1])
    s[i] = s[i-1] + y

x_values = np.arange(1, n+1)


plt.plot(x_values, s)
plt.show()

