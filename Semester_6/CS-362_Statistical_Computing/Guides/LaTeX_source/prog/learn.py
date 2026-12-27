import numpy as np
# 1. perceptron for AND with targets -1, +1
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]]); t = np.array([-1, -1, -1, 1])
w, b = np.zeros(2), 0.0
for epoch in range(1, 100):
    errors = 0
    for x, target in zip(X, t):
        y = 1 if w @ x + b > 0 else -1
        if y != target: w += target * x; b += target; errors += 1
    if errors == 0: break
print("perceptron: w =", w, " b =", b, " epochs =", epoch)

# 2. logistic regression by gradient descent: hours of study, passed?
h = np.array([1, 2, 3, 4, 5, 6.0]); p = np.array([0, 0, 1, 0, 1, 1])
a, c = 0.0, 0.0
for _ in range(50000):
    q = 1 / (1 + np.exp(-(a + c * h)))
    a -= 0.05 * (q - p).sum(); c -= 0.05 * ((q - p) * h).sum()
print("logistic: a = %.3f, b = %.3f, 50%% at %.2f hours" % (a, c, -a / c))

# 3. a test without tables: throw a fair coin 100 times, 100,000 times
heads = np.random.default_rng(0).binomial(100, 0.5, 100000)
print("share of trials with 60 or more heads:", (heads >= 60).mean())
