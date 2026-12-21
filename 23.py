import torch

# finding the min, max, mean, sum (tensor aggregation)

x = torch.arange(0, 100, 10)
print(x)
print(torch.min(x),x.min())
print(torch.max(x),x.max())
# mean needs to be float32 not int
print(torch.mean(x.type(torch.float32)),x.type(torch.float32).mean())

print(torch.sum(x),x.sum())

# positional min and max
# you get index of min value
print(x.argmin())

print(x.argmax())