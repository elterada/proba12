import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 1, 1000)

def distorted(lam, alpha):
    return np.exp(-lam * alpha * x)

y = distorted(0.3, 2)

plt.plot(x, y)
plt.show()