import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 1000)

def exp_cdf(lam):
    return 1 - np.exp(-lam * x)

def exp_dcdf(lam):
    return np.exp(-lam * x)

def distortion(alpha):
    return x**alpha

fig, ax = plt.subplots(2, 2, figsize=(10, 10))

ax[0,0].plot(x, exp_cdf(0.3))
ax[0,0].set_title('F(x) = 1-exp(-0.3x)')

ax[0,1].plot(x, exp_dcdf(0.3))
ax[0,1].set_title('1 - F(x)')

ax[1,0].plot(x, distortion(2))
ax[1,0].set_title('Distortion function g(x)=x^2')

ax[1,1].plot(x, distortion(exp_cdf(0.3)))
ax[1,1].set_title('Distorted distribution')

plt.tight_layout()
plt.show()

