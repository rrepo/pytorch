import torch

# tensor datatype is a big issue of pytorch
# tensor not right datatype
# tensor not right shape cpu/gpu/tpu
# tensor not on the right devicde

float_32_tensor = torch.tensor(
    [3.0, 6.0, 9.0], dtype=None, device=None, requires_grad=False
)

print(float_32_tensor)

float_16_tensor = float_32_tensor.type(torch.float16)
print(float_16_tensor)

