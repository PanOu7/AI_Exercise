# Given input $X$ with shape (1, 4) and weights W with shape (4, 3), perform matrix multiplication.
import numpy as np
# Input matrix (1,4)
X = np.array([1,2,3,4])# shape (1,4) result is (4,)
W=np.random.rand(4,3)

Z = np.dot(X, W)  #(4,)  ·  (4,3)=result is (3,) Z = XW (1×4)⋅(4×3)→(1×3)
print("Transpose of X:\n", X.T)
print("Shape of X:", X.shape)
print("Shape of W:", W.shape)
print("Shape of Z:", Z.shape)
print("Z:\n", Z)