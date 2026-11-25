from pathlib import Path

import numpy as np

a = np.array([3.0, 2.0])
b = np.array([1.0, 4.0])

print("a + b", a + b)
print("2 * a", 2 * a)
print("-a   ", -a)
print("2a - b", 2 * a - b)


# DRAW

import matplotlib.pyplot as plt

plt.figure(figsize=(5, 5))
for v, name in [(a, "a"), (b, "b"), (a + b, "a+b")]:
    plt.arrow(0, 0, v[0], v[1], head_width=0.15, length_includes_head=True)
    plt.text(v[0], v[1], name)
plt.xlim(-1, 6)
plt.ylim(-1, 7)
plt.grid(True)
plt.gca().set_aspect("equal")
plt.savefig(Path(__file__).resolve().parent / "vectors.png")
print(f"Saved to {Path(__file__).resolve().parent / 'vectors.png'}")
