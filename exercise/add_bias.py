# Add a bias vector b of shape (1, 3) to a matrix Z of shape (2, 3).

import numpy as np

b = np.array([[0.5,0.5,0.5]])

Z = np.array([[1,2,3],
              [4,5,6]])



result = Z + b

print(result)