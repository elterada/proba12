import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from itertools import combinations

file_path = r"C:\Users\Dingo\Dropbox\My PC (DESKTOP-H3U57R8)\Downloads\corr-mx.xlsx"

df = pd.read_excel(file_path, header=None)

matrix = df.to_numpy()

matrix1 = np.abs(matrix)

i_lower = np.tril_indices(matrix1.shape[0], -1)
matrix1[i_lower] = matrix1.T[i_lower]


#összeget számoló fv.

def sum(matrix, indices):
    val = 0

    for i, j in combinations(indices, 2):
        val += matrix[i, j]

    return val


#összes 7es kombináció

index_combinations = list(combinations(range(20), 7))

#változók, amikkel nyomon követjük a minimumot

min = float('inf')
best = None

#végigmegyünk a kombinációkon

for comb in index_combinations:
    rel = sum(matrix1, comb)
    if rel < min:
        min = rel
        best = comb

print("Legjobb 7: ", best)
print("Minimum: ", min)

sns.heatmap(matrix1, annot=True, cmap='coolwarm')
plt.show()




