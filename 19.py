import torch

# manipulating tensors

tensor = torch.tensor([1, 2, 3])

# tensor = tensor + 10
# print(tensor)

# tensor = tensor * 10
# print(tensor)

# tensor = tensor - 10
# print(tensor)

# add = torch.add(tensor, 10)
# mul = torch.mul(tensor, 10)
# print(mul)

# mutrix multiplication
# element-wise multipicatio
# mutrix multiplication

# dot product
# https://www.mathsisfun.com/algebra/matrix-multiplying.html

# element wise
print(tensor * tensor)

# dot product
matmul = torch.matmul(tensor, tensor)
# 1*1 + 2*2 + 3*3
print("matamul", matmul)

# slow↓
value = 0
for i in range(len(tensor)):
    value += tensor[i] * tensor[i]
print("value", value)

