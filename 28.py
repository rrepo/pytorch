import torch
import numpy as np

# numpy array to tensor
array = np.arange(1.0, 8.0)
tensor = torch.from_numpy(array)
print(array, "\n", tensor)

# numpy default data type is float 64
# pytorch default is float 32

