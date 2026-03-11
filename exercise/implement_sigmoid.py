# Implement the Sigmoid function sigma(z) = {1}/{1 + e^{-z}} for an input array z

# Sigmoid function ဆိုတာ Neural Network တွင် အသုံးများတဲ့ activation function တစ်ခုဖြစ်ပြီး output ကို 0 နဲ့ 1 ကြားမှာ map လုပ်ပေးပါတယ်။

# σ(z)=1+e−z1​

# z = input (တစ်ခုချင်းစီ)

# e = Euler number ≈ 2.718

# Output = always 0 ~ 1

# Sigmoid function ကို binary classification neural network တွင် output layer တွင် အသုံးပြုပါတယ်။

# 0 နီး → class 0

# 1 နီး → class 1

import numpy as np

z = np.array([-2, 0, 2])

sigmoid = 1 / (1 + np.exp(-z))

print(sigmoid)