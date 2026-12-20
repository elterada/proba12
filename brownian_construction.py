import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

def initial_process(seed=None):
    rng = np.random.default_rng(seed)           #random number generator
    Y_10 = float(rng.standard_normal(1))        #standard normal variable
    grid = np.array([0.0, 1.0])                 #time grid (partition)
    values = np.array([0.0, Y_10])              #defines values on the partition points

    return grid, values, rng                    #returns are to be fed to the recursion defined below

def R_rule(t_left, t_right, x_left, x_right, rng):
    n = int(np.log2(1 / (t_right - t_left)))                            #current level
    noise = rng.standard_normal()                                       #standard normal variable
    return 0.5 * (x_left + x_right) + (1 / (2**((n+2)/2))) * noise      #rule


def refine_process(grid, values, rng, R_rule):
    new_points = []
    new_values = []

    for i in range(len(grid) - 1):                                  #loop over each interval
        t_left, t_right = grid[i], grid[i+1]                        #time points at the ends of interval
        x_left, x_right = values[i], values[i+1]                    #values at the ends of interval
        t_mid = 0.5 * (t_left + t_right)                            #new partition point
        x_mid = R_rule(t_left, t_right, x_left, x_right, rng)       #mid point using the R_rule
        new_points += [t_left, t_mid]
        new_values += [x_left, x_mid]

    new_points.append(grid[-1])
    new_values.append((values[-1]))

    return np.array(new_points), np.array(new_values)

def interpolate(grid, values):                             #simple interpolation
    return interp1d(grid, values, kind='linear')

grid, values, rng = initial_process(seed=42)

# Refine several times
for n in range(5):                                                      #runs the refine_process
    grid, values = refine_process(grid, values, rng, R_rule)
    print(f"After level {n+1}:")
    print("grid =", grid)
    print("values =", values)
    print()

# Plot result
t_vals = np.linspace(0, 1, 400)
X = interpolate(grid, values)
plt.plot(t_vals, X(t_vals))
plt.scatter(grid, values, color='red', s=20)
plt.title("Brownian motion construction")
plt.xlabel("t")
plt.ylabel("X_n(t)")
plt.show()






