import numpy as np


A = np.array([
    [1, 2, -1],
    [2, -3, 1],
    [-3, 1, 4]
], dtype=float)


B = np.array([3, -9, 14], dtype=float)

aug = np.hstack((A, B.reshape(-1, 1)))


n = len(B)
for i in range(n):
    
    aug[i] = aug[i] / aug[i, i]
    
    
    for j in range(n):
        if i != j:
            aug[j] = aug[j] - aug[j, i] * aug[i]


solution = aug[:, -1]

print("Gauss-Jordan Solution:")
print(f"x = {solution[0]:.2f}, y = {solution[1]:.2f}, z = {solution[2]:.2f}")
