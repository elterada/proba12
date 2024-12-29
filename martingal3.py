import numpy as np
import matplotlib.pyplot as plt

import math

n = int(input("n = "))
l = float(input("l = "))

s = np.zeros(n)
z = np.zeros(n)

for i in range(1, n):
    y = np.random.choice([-1, 1])
    s[i] = s[i-1] + y
    z[i] = math.exp(l*s[i-1]) / (np.cosh(l))**i-1

x_values = np.arange(1, n+1)

plt.subplot(2, 1, 1)
plt.plot(x_values, s)
plt.title(f"Szimmetrikus bolyongás n = {n} esetben")
plt.grid()

plt.subplot(2, 1, 2)
plt.plot(x_values, z)
plt.title(f"e^l*S_n martingál l = {l} esetben")
plt.grid()

plt.tight_layout()
plt.show()