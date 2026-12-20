import torch

# tensor datatype is a big issue of pytorch
# tensor not right datatype
# tensor not right shape cpu/gpu/tpu
# tensor not on the right devicde

# float_32_tensor = torch.tensor(
#     [3.0, 6.0, 9.0], dtype=None, device=None, requires_grad=False
# )


# float_16_tensor = float_32_tensor.type(torch.float16)
# print(float_16_tensor * float_32_tensor)

# int_32_tensor = torch.tensor([3,6,8], dtype=torch.int32)
# print(float_32_tensor * int_32_tensor)

### getting information from tensor (attribute)
# tensor not right datatype - you can use `tensor.dtype`
# tensor not right shape cpu/gpu/tpu - to get shape `tensor.shape`
# tensor not on the right devicde - to get device `tensor.device`

some_tensor = torch.rand(3, 4)


print(f"data type {some_tensor.dtype}")
print(f"shape {some_tensor.shape}")
print(f"device {some_tensor.device}")
