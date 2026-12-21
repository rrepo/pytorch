import torch

"""
common errors shape errors
2 rules
1. match inner dimensions
`(3,2) @ (3,2)` won't work
`(2,3) @ (3,2)` works
`(3,2) @ (2,3) works
2. result shape is outer demensions
`(2,3) @ (3,2) ` -> (2,2)
`(3,2) @ (2,3) -> (3,3)
"""

# ↓error
# torch.matmul(torch.rand(3, 2), torch.rand(3, 2))

# ↓ okay
# torch.matmul(torch.rand(3, 2), torch.rand(2, 3))

print(torch.matmul(torch.rand(10, 10), torch.rand(10, 10)))

