
# Implement the ReLU activation function f(x) = \max(0, x) on the given array.

#f(x)=max(0,x)
# ReLU activation function ကို NumPy နဲ့ implement လုပ်ထားတာပါ။
# ReLU ဆိုတာက Neural Network တွေမှာ အသုံးများတဲ့ activation function တစ်ခုပါ။

# x က 0 ထက်ငယ်ရင် → 0 ပြန်ပေးမယ်

# x က 0 ထက်ကြီးရင် → x ကိုပဲ ပြန်ပေးမယ်


# AI / Neural Network မှာ ဘာကြောင့်သုံးသလဲ

# ReLU ကို သုံးတာက

# negative value တွေကို 0 ဖြစ်အောင် cutoff လုပ်တယ်

# model ကို learning မြန်စေတယ်

# deep learning မှာ most popular activation function

import numpy as np

x = np.array([-3, -1, 0, 2, 5])

relu = np.maximum(0, x)

print(relu)