# Transpose a 3 x 2 matrix into a 2 x 3 matrix.

import numpy as np

A = np.array([[1,2],
              [3,4],
              [5,6]])

AT = A.T

print(AT)
print(AT.shape)