import numpy as np

rng = np.random.default_rng(0)

# a fair die
p = np.full(6, 1/6)

print("sum of probabilities, ", p.sum())

# law of large numbers: the sample mean approaches 3.5
for n in [10, 100, 10_000, 1_000_000]:
    rolls = rng.integers(1, 7, size=n)
    print(f"{n:>9} mean: {rolls.mean():.4f}")

# Expectations and variance straight from distribution
values = np.arange(1, 7)
E = (values * p).sum()
Var = (((values - E) ** 2) * p).sum()
print("E = ", E, "Var = ", round(Var, 4), "std = ", round(Var ** 0.5, 4))

# Conditional probability by counting 
a = rng.integers(1, 7, size=1_000_000)
b = rng.integers(1, 7, size=1_000_000)
first_is_3 = a == 3
print("P(sum=8 | first=3) ~", ((a + b)[first_is_3] == 8).mean())   # exact answer: 1/6
