import numpy as np
import matplotlib.pyplot as plt

import random

n = int(input("n = "))

z = np.zeros(n)
s = np.zeros(n)

for i in range(1, n):
    y = np.random.choice([-1, 1])
    s[i] = s[i-1] + y
    z[i] = np.square(s[i-1]) - i


x_values = np.arange(1, n+1)

plt.subplot(2, 1, 1)
plt.plot(x_values, s)
plt.title("Szimmetrikus bolyongás")
plt.grid()

plt.subplot(2, 1, 2)
plt.plot(x_values, z)
plt.title("S_n+1^2 = S_n^2 - n")
plt.grid()

plt.tight_layout()
plt.show()


