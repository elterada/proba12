import numpy as np

def yule_walker(X, p):

    n = len(X)

    #center
    X = X - np.mean(X)

    #sample acvf
    gamma = np.zeros(p+1)

    for k in range(p+1):
        #sum the elements starting from k+1 to n with elements starting from 1 up to n-k to get
        # n*gamma(k) = sum_t x_t * x_t-k
        gamma[k] = np.sum(X[k:] * X[:n-k]) / n

    #sample covariance matrix
    Gamma = np.zeros((p,p))

    for i in range(p):
        for j in range(p):
            Gamma[i,j] = gamma[abs(i-j)]

    #solve Gamm*phi = gamma to get phi_YW
    #don't miss that gamma[0] is sigma^2 no phi
    #np.linalg.solve(A,b) solves Ax = b

    phi = np.linalg.solve(Gamma, gamma[1:])

    #solve for sigma^2

    sigma2 = gamma[0] - phi @ gamma[1:]

    return phi, sigma2

#example

n = 1000
X = np.zeros(n)
eps = np.random.randn(n)

for t in range(2, n):
    X[t] = 0.6 * X[t-1] + 0.2 * X[t-2] + eps[t]

phi, sigma2 = yule_walker(X, 2)

print('Coefficients =', phi)
print('Noise variance=', sigma2)

#the estimates should be close to [0.6, 0.2] and 1





