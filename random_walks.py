import numpy as np
import matplotlib.pyplot as plt

 # parameters
M = int(input('number of simulations = '))
t = int(input('number of time steps = '))


steps = np.random.choice([-1, 1], size=(M, t)).T
origin = np.zeros((1, M))
rw_paths = np.concatenate([origin, steps]).cumsum(axis=0)


# plotting
plt.plot(rw_paths)
plt.xlabel('t')
plt.ylabel('values')

plt.show()