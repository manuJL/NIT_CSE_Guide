import numpy as np
f = lambda s: 2 / (1 + np.exp(-s)) - 1            # bipolar sigmoid
df = lambda y: 0.5 * (1 - y * y)                  # its derivative, from the output

# one step for the network of NIT Hamirpur (EE-370, 2020 Q1b and 2023 Q2)
x = np.array([0.0, 1.0]); target = 1.0; eta = 0.25
V = np.array([[0.6, -0.1], [-0.3, 0.4]]); vb = np.array([0.3, 0.5])   # to Z1, to Z2
w = np.array([0.4, 0.1]); wb = -0.2                                   # to Y
for step in (1, 2):
    z = f(V @ x + vb); y = f(w @ z + wb)
    print("step", step, " z =", z.round(4), " y = %.4f" % y)
    dy = (target - y) * df(y); dz = dy * w * df(z)                    # errors go back
    w = w + eta * dy * z; wb += eta * dy
    V = V + eta * np.outer(dz, x); vb = vb + eta * dz
    if step == 1: print("  w =", w.round(4), "wb = %.4f" % wb, "\n  V =", V.round(4).tolist(), "vb =", vb.round(4))

# the same rule learns XOR with 3 hidden neurons
X = np.array([[-1, -1], [-1, 1], [1, -1], [1, 1.0]]); T = np.array([-1, 1, 1, -1.0])
rng = np.random.default_rng(3); V = rng.normal(size=(3, 2)); vb = rng.normal(size=3); w = rng.normal(size=3); wb = 0.0
for epoch in range(3000):
    for x, t in zip(X, T):
        z = f(V @ x + vb); y = f(w @ z + wb); dy = (t - y) * df(y); dz = dy * w * df(z)
        w = w + 0.2 * dy * z; wb += 0.2 * dy; V = V + 0.2 * np.outer(dz, x); vb = vb + 0.2 * dz
print("XOR:", [round(float(f(w @ f(V @ x + vb) + wb)), 2) for x in X])
