import torch
import pandas as pd
import numpy as np
import matplotlib as plt

# print(torch.__version__)

# introduction to tensor

# scalar
# torch.Tensor can create tensor
scalar = torch.tensor(7)
print(scalar)
print(scalar.ndim)  # demention 次元
print(scalar.item())  # tensor back as python int

# vector
vector = torch.tensor([7, 7])
print(vector)
print(vector.ndim)
print(vector.shape)  # 2 element

# MATRIX
MATRIX = torch.tensor([[7, 8], [9, 10]])
print(MATRIX)
print(MATRIX.ndim)
print(MATRIX[0])
print(MATRIX.shape)

# TENSOR
TENSOR = torch.tensor([[[1, 2, 3], [3, 6, 9], [2, 4, 5]]])
print(TENSOR)
print(TENSOR.ndim)
print(TENSOR.shape)
print(TENSOR[0])