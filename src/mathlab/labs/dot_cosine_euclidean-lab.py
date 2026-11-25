import numpy as np

short_doc = np.array([1.0, 1.0])
long_doc = np.array([10.0, 10.0])  # same direction, 10x longer
other = np.array([1.0, 2.0])
q = np.array([1.0, 1.0])

# Dot vs cosine vs Euclidean when length differs
for name, d in [("short_doc", short_doc), ("long_doc", long_doc), ("other", other)]:
        print(name,
            "dot   : ", round(np.dot(q,d), 2),
            "cosize: ", round(np.dot(q,d)/(np.linalg.norm(q)*np.linalg.norm(d)), 2),
            "euclidean: ", round(np.linalg.norm(d - q), 2))