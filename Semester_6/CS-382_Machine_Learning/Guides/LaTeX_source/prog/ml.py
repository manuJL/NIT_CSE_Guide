import math
# 1. k-means in one dimension (NIT Hamirpur, CS-652, Nov 2023, Q4)
X = dict(A=0.1, B=0.6, C=0.8, D=2.0, E=3.0)
c = [0.1, 0.6]
while True:
    g = [[k for k in X if abs(X[k]-c[0]) <= abs(X[k]-c[1])],
         [k for k in X if abs(X[k]-c[0]) >  abs(X[k]-c[1])]]
    new = [sum(X[k] for k in s) / len(s) for s in g]
    print(g, [round(m, 2) for m in new])
    if new == c: break
    c = new

# 2. gradient descent for y = w*x (NIT Kurukshetra, Nov 2021, Q2c)
x, y, w = [1, 2, 3, 4], [2, 4, 6, 8], 0.0
for step in range(1, 6):
    grad = sum(2 * (w*a - b) * a for a, b in zip(x, y)) / len(x)
    w -= 0.05 * grad
    print("step", step, "w =", round(w, 4))
