import numpy as np

rng = np.random.default_rng(1)

prevalence = 0.01      # P(sick)
sensitivity = 0.99     # P(positive | sick)
false_pos = 0.05       # P(positive | healthy)

# Bayes rule
p_positive = sensitivity * prevalence + false_pos * (1 - prevalence)
posterior = sensitivity * prevalence / p_positive
print("P(sick | positive) by Bayes:", round(posterior, 4))

# 2. Check it by simulation: 1,000,000 people
N = 1_000_000
sick = rng.random(N) < prevalence
test_positive = np.where(sick, rng.random(N) < sensitivity, rng.random(N) < false_pos)
print("simulated:", round(sick[test_positive].mean(), 4))

# 3. What if the disease is more common? Watch the posterior move
for prev in [0.001, 0.01, 0.1, 0.5]:
    pp = sensitivity * prev + false_pos * (1 - prev)
    print(f"prevalence {prev:>5}: P(sick | positive) = {sensitivity * prev / pp:.3f}")