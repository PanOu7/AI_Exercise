# Calculate the sum of elements along each row (axis 1) for a 3 x 4 matrix.

# axis=0 → column-wise sum (columns ကို စု)

# axis=1 → row-wise sum (rows ကို စု)

# သင့် code မှာ axis=1 ဆိုတာ row အလိုက် sum ဖြစ်ပါတယ်။
import numpy as np
A = np.array([[1,2,3,4],
              [5,6,7,8],
              [9,10,11,12]])

row_sum = np.sum(A, axis=1)

print(row_sum)