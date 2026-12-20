import numpy as np

# tree is represented with (i, j) nodes
# i is the time step, j is the ordered price outcome (from highest to lowest)

# formulae: S_i,j = S_0 * u^j * d^i-j

# C_i,j is the contract price at each node
# C_N,j is the final payoff:
# considering a European Call option, C_N,j = max{S_N,j - K, 0}

# parameters

S0 = 100    # initial stock price
K = 100     # strike price
T = 1       # time to maturity
r = 0.06    # interest rate 6%
N = 3       # number of time steps
u = 1.1     # up-factor
d = 1/u     # down-factor

opttype = 'C'   # option type 'Call'

def bin_tree(S0, K, T, r, N, u, d, opttype='C'):
    
