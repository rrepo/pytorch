import torch
import pandas as pd
import numpy as np
import matplotlib as plt

### random tensors
"""
random tensors are important
becaus neural networks starts with random numbers
"""

# create a random tensor of size (3,4)
random_tensor = torch.rand(3, 4)
print(random_tensor)
print(random_tensor.ndim)

random_image_size_tensor = torch.rand(size=(224, 224, 3))
# print(random_image_size_tensor)
print(random_image_size_tensor.ndim)
