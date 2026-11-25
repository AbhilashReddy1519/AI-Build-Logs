import time

import numpy as np

a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 5.0, 6.0])

print(a + b, a * b, a * 2)

print(a.shape, a.dtype)

m = np.array([[1, 2, 3], [4, 5, 6]])

print(m.shape)
print(m[0, :])
print(m[:, 1])
print(m.sum(axis=0), m.sum(axis=1))

print(m + np.array([10, 20, 30]))

# Vectorized vs loop
x = np.random.rand(1_000_000)
t = time.perf_counter()
total = 0.0
for v in x:
    total += v * v

loop_time = time.perf_counter() - t

t = time.perf_counter()
total_np = np.sum(x * x)
np_time = time.perf_counter() - t

print(f"loop: {loop_time:.4f}s, numpy: {np_time:.6f}s")