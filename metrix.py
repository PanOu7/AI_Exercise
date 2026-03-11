# # Import numpy library
# import numpy as np

# # Create a 4x3 matrix
# matrix  = np.array([
#     [1, 2, 3,4,5],
#     [6, 7, 8,9,10],
#     [11, 12, 13,14,15],
#     [16, 17,18,19,20]
# ])

# # Print the matrix
# print("4 x 5 Matrix:")
# print(matrix)

# # Print matrix shape
# print("\nMatrix Shape:", matrix.shape)

# # Print number of rows and columns
# rows, cols = matrix.shape
# print("Rows:", rows)
# print("Columns:", cols)


# //this is ramdom
# Import numpy library
import numpy as np

# Set random seed (for reproducibility)
np.random.seed(42)

# Create a random 4x5 matrix
matrix = np.random.randint(0, 21, (4, 5))

# Print the matrix
print("4 x 5 Random Matrix:")
print(matrix)

# Print matrix shape
print("\nMatrix Shape:", matrix.shape)

# Print number of rows and columns
rows, cols = matrix.shape
print("Rows:", rows)
print("Columns:", cols)