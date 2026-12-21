import torch

# reshaping, stacking, squeezing and unsqueezing
"""
reshaping -  change dimensions shape
view - view keep the same memory reference
stacking - combine multiple tensor on top of each other (vstack, hstack)
squeeze - remove all 1 dimensions from a tensor
unsqueeze- add a 1 dimensionsto a tensor
permute - return aview of input with dimension permuted
"""

x = torch.arange(1.0, 10.0)
print(x.shape)

# add an extra dimension
x_reshaped = x.reshape(1, 9)
print(x_reshaped, x_reshaped)

# view
z = x.view(1, 9)
print(z, z.shape)

z[:, 0] = 5
print(x, z)

# stack tensors on top of the each other
x_stack = torch.stack([x, x, x, x], dim=0)
print(x_stack)

x_squeeze = x_reshaped.squeeze()
print(x_squeeze)
print(x_squeeze.shape)

print(f"privios tensor: {x_reshaped,x_reshaped.shape}")
print(f"remove extra dimensions: {x_squeeze, x_squeeze.shape}")

# unsqueeze() add single dimension

x_unsqueezed = x_squeeze.unsqueeze(dim=0)
print(x_unsqueezed, x_unsqueezed.shape)


# permute -return view of original tensor order (reference)

x_original = torch.rand(size=(224, 224, 3))

x_permuted = x_original.permute(2, 0, 1)  # 0->1 1->2 2->0
print(x_permuted.shape)
