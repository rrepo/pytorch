import torch

# indexing selecting data from tensors

x = torch.arange(1, 10).reshape(1, 3, 3)

print(x[0])
print(x[0][0])

print(x[0][2][2])

# : selects all dimentions
print(x[:, 0])

print(x[:, :, 1])

print(x[:, 1, 1])

print(x[0, 0, :])

print(x[:, 2, 2])
