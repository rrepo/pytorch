import torch

# shapes for matrix multiplication
tensor_A = torch.tensor([[1, 2], [3, 4], [5, 6]])

tensor_B = torch.tensor([[7, 10], [8, 11], [9, 12]])

# matmul == mm

# print(torch.mm(tensor_A, tensor_B))

"""
to fix shape issue, fix using
transpose switches the axes or dimesions of a given tensor
"""

print(tensor_B, tensor_B.shape)

print(tensor_B.T, tensor_B.T.shape)

print(torch.mm(tensor_A, tensor_B.T))
