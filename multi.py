# import numpy as np

# # Create two 5x4 matrices
# A = np.random.randint(1,10,(5,4))
# B = np.random.randint(1,10,(5,4))

# # Transpose A
# A_T = A.T

# # Matrix multiplication
# result = B @ A_T

# print("Matrix A shape:", B.shape)
# print(B)

# print("\nMatrix B shape:", A.shape)
# print(A)

# print("\nTranspose of B shape:", A_T.shape)
# print(A_T)

# print("\nResult shape:", result.shape)
# print(result)


import numpy as np

# Create two 5x4 matrices
A = np.random.randint(1,10,(5,4))
B = np.random.randint(1,10,(5,4))

# Transpose A
A_T = A.T

# Matrix multiplication
result = B @ A_T  # 5x4 × 4x5 → 5x5

# Print shapes
print("B shape:", B.shape)
print("A shape:", A.shape)
print("A_T shape:", A_T.shape)
print("Result shape:", result.shape)

# Example: expand_dims
A_exp = np.expand_dims(A, axis=0)  # add new axis in front
print("\nA expanded shape (axis=0):", A_exp.shape)

B_exp = np.expand_dims(B, axis=2)  # add new axis at end
print("B expanded shape (axis=2):", B_exp.shape)

# Example: multiply using broadcasting
# B_exp: (5,4,1), A_exp: (1,5,4)
# We need to transpose to match shapes for broadcasting
result_broadcast = np.sum(B_exp * A_exp.transpose(1,0,2), axis=2)
print("Result using broadcasting shape:", result_broadcast.shape)