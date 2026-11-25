import matplotlib.pyplot as plt
import numpy as np

vec = np.array([2, 3])

plt.figure(figsize=(5,5))

for v, name in [(vec, "normal"), (2 * vec, "scaled +ve"), (-1 * vec, "scaled -ve")]:
    plt.arrow(0, 0, v[0], v[1], head_width=0.2, length_includes_head=True)
    plt.text(v[0], v[1], name)

plt.text(0, 0, "origin", color="blue")
plt.axvline(0, color="black", linewidth=1.2)
plt.axhline(0, color="black", linewidth=1.2)
plt.xlim(-4, 6); plt.ylim(-4, 8); plt.grid(True); plt.gca().set_aspect("equal")


# Cosine Similarity
# Formular = sum(a_i*b_i)/(sum(a_i)*sum(b_i));
# norm = length or magnitude of vector => norm = sqrt(a^2 + b^2) as pythogoras theorem
for v in [(2 * vec), (-1 * vec)]:
    print(np.dot(vec,v)/(np.linalg.norm(v)*np.linalg.norm(vec)))
    