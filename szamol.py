import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima_process import ArmaProcess
from statsmodels.tsa.stattools import acf

def arma_model(phi=(), theta=()):
    return ArmaProcess(np.r_[1.0, -np.asarray(phi, dtype=float)],
                       np.r_[1.0, np.asarray(theta, dtype=float)])

def simulate(model, n, seed, burnin=500):
    """approximate the stationary solution"""
    if not model.isstationary:
        raise ValueError('AR root not outside the unit circle!')
    rng = np.random.default_rng(seed)
    return model.generate_sample(nsample=n, burnin=burnin, distrvs=rng.standard_normal)

def empirical_acf(x, lags=20):
    """use the common denominator n in every sample correlation"""
    return acf(x, nlags=lags, adjusted=False, fft=False)

def show_run(model, n=200, seed=2026, burnin=500, lags=20):
    x = simulate(model, n, seed, burnin)
    h = np.arange(lags+1)
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.3), constrained_layout=True)
    axes[0].plot(np.arange(1, n+1), x, color='#246779', linewidth=0.9)
    axes[0].set(xlabel='Retained time index', ylabel='Simulated observation',
                title=f'n={n}, seed={seed}, burn-in={burnin}')
    axes[1].plot(h, empirical_acf(x, lags), 'o-', color='#246779',
                 markersize=3, label='Empirical acf')
    axes[1].plot(h, model.acf(lags=lags + 1), 's--', color='#b35335',
                 markersize=3, label='Theoretical ACF')
    axes[1].axhline(0, color='0.7', linewidth=0.6)
    axes[1].set(xlabel='lag', ylabel='Autocorrelation', ylim=(-1.05, 1.05))
    axes[1].legend(frameon=False, fontsize=9)
    return fig

phi = [0.6]
theta = [0.4]
seed = 2026
model = arma_model(phi, theta)
print('AR roots:', model.arroots, 'MA roots:', model.maroots)
print('Causal:', model.isstationary, 'Invertible:', model.isinvertible)

show_run(model, seed=seed)
plt.show()