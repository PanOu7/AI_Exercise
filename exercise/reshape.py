# Reshape a 1D array of 12 elements into a 2D matrix of shape (4, 3).
import numpy as np
arr = np.arange(12)

matrix = arr.reshape(4,3)

print(matrix)