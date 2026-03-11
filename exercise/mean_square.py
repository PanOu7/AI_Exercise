# Calculate the Mean Squared Error between the actual labels and predictions.
# MSE=n1​∑(ytrue​−ypred​)2

# ytrue → အမှန်တကယ် labels

# ypred​→ model prediction
# n→ sample count

# | i | y_true | y_pred | Error (y_true - y_pred) | Squared Error |
# | - | ------ | ------ | ----------------------- | ------------- |
# | 0 | 3      | 2.5    | 0.5                     | 0.25          |
# | 1 | -0.5   | 0.0    | -0.5                    | 0.25          |
# | 2 | 2      | 2      | 0                       | 0             |
# | 3 | 7      | 8      | -1                      | 1             |

# Sum of squared errors: 0.25+0.25+0+1=1.5
# Mean: 1.5/4=0.375
# y_true - y_pred → prediction error (အမှန်နဲ့ ချိန်ညှိချက်)

# (y_true - y_pred)**2 → error² (negative value ကို eliminate)

# np.mean(...) → all samples အတွက် average

# 💡 အကျိုးသက်ရောက်မှု

# MSE = 0 → perfect prediction

# MSE ကြီး → prediction နဲ့ အမှန် labels ကြား ကွာခြားချက်များ ကြီး
import numpy as np

y_true = np.array([3, -0.5, 2, 7])
y_pred = np.array([2.5, 0.0, 2, 8])

mse = np.mean((y_true - y_pred)**2)

print(mse)