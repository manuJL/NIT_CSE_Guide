import math, numpy as np

def grover(n, target):
    N = 2 ** n
    a = np.full(N, 1 / math.sqrt(N))     # equal superposition
    for k in range(1, 9):
        a[target] *= -1                  # oracle: turn the sign
        a = 2 * a.mean() - a             # mirror at the average
        print(k, round(a[target] ** 2, 3), end="   ")
    print()

grover(3, 5)
grover(5, 5)
