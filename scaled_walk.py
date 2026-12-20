import numpy as np
import matplotlib.pyplot as plt

def simple_walk(n_steps):
    step = np.random.choice([-1,1], n_steps)
    step[0] = 0
    walk = np.cumsum(step)

    return walk

def scaled_walk(n_steps, T):
    step = np.random.choice([-1, 1], size=n_steps)
    step[0] = 0

    walk = np.cumsum(step)

    s_walk = walk / np.sqrt(n_steps)

    time = np.linspace(0, T, n_steps)

    return time, s_walk

t, s_500 = scaled_walk(100, 5)

plt.plot(t, s_500)
plt.show()