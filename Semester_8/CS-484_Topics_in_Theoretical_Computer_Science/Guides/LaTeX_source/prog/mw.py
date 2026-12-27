import numpy as np
G = np.array([[20, -20, 50],          # what row player A wins
              [-25, 25, -25],
              [20, -50, 50]])
w, eta = np.ones(3), 0.01
mix_a, mix_b, T = np.zeros(3), np.zeros(3), 200000
for t in range(T):
    p = w / w.sum()                   # A mixes according to the weights
    j = np.argmin(p @ G)              # B gives the best answer
    w *= np.exp(eta * G[:, j] / 50)   # reward good rows
    w /= w.max()
    mix_a += p; mix_b[j] += 1
a, b = mix_a / T, mix_b / T
print("A mixes", a.round(3), "  B mixes", b.round(3))
print("A gets at least %.2f, B gives at most %.2f"
      % ((a @ G).min(), (G @ b).max()))
