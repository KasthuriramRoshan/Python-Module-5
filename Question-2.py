import numpy as np

x = np.array([10, 20, 30, 40, 50])
y = np.array([15, 20, 25, 45, 50])

indices = np.where(x >= y)

print("x =", x)
print("y =", y)
print("Indices where x >= y:", indices)