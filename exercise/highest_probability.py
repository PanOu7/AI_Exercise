# Find the index of the highest probability for each sample in a prediction matrix.

# prediction matrix မှာ အမြင့်ဆုံး probability ရှိသော index ကို ရှာတာ ဖြစ်ပါတယ်
# np.argmax(array, axis=1) → row-wise အမြင့်ဆုံး element ရဲ့ index ကို return

# axis=0 → column-wise အမြင့် index
# np.argmax သုံးတဲ့အချိန် axis parameter သေချာသတ်မှတ်ဖို့အရေးကြီးပါတယ်။
# axis မသတ်မှတ်ဘူးဆိုရင် flattened array index return လုပ်မယ်။

import numpy as np

predictions = np.array([
    [0.1, 0.7, 0.2],
    [0.8, 0.1, 0.1],
    [0.3, 0.4, 0.3]
])

labels = np.argmax(predictions, axis=1) #Column-wise index ရှာချင်ရင်
index = np.argmax(predictions)  # axis=None
print(np.argmax(predictions))# output could be > number of columns
print(labels)
print(index)