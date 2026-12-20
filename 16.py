import torch

one_to_ten = torch.arange(start=1, end=11, step=1)

ten_zeros = torch.zeros_like(input=one_to_ten)
print(ten_zeros)
