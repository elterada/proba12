import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#covariance and correlation matrix

cov_matrix = np.fromfunction(
    lambda i, j: np.minimum(i+1, j+1),
    (10, 10)
)

corr_matrix = np.fromfunction(
    lambda i,j: np.sqrt(np.minimum(i+1, j+1) / np.maximum(i+1, j+1)),
    (10, 10)
)



#heatmaps

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

sns.heatmap(cov_matrix, ax = axes[0], annot=True, cmap='coolwarm', cbar=False)

axes[0].set_title('Covariance matrix')
axes[0].set_xlabel('s')
axes[0].set_ylabel('t')

sns.heatmap(corr_matrix, ax = axes[1], annot=True, fmt=".3f", cmap='coolwarm', cbar=True)

axes[1].set_title('Correlation matrix')
axes[1].set_xlabel('s')
axes[1].set_ylabel('t')

plt.tight_layout()
plt.show()