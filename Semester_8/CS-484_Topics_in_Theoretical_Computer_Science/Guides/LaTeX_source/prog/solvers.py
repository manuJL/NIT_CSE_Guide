import numpy as np

def run(k):                                  # k x k grid, k*k unknowns
    n = k * k
    T = 2 * np.eye(k) - np.eye(k, k=1) - np.eye(k, k=-1)
    A = np.kron(T, np.eye(k)) + np.kron(np.eye(k), T)
    b = np.random.default_rng(1).random(n)
    stop = 1e-6 * np.linalg.norm(b)
    ev = np.linalg.eigvalsh(A)

    x, steepest = np.zeros(n), 0             # steepest descent
    r = b.copy()
    while np.linalg.norm(r) > stop:
        x += (r @ r) / (r @ A @ r) * r
        r = b - A @ x; steepest += 1

    x, cg = np.zeros(n), 0                   # conjugate gradients
    r = b.copy(); p = r.copy()
    while np.linalg.norm(r) > stop:
        Ap = A @ p
        alpha = (r @ r) / (p @ Ap)
        x += alpha * p
        new = r - alpha * Ap
        p = new + (new @ new) / (r @ r) * p
        r = new; cg += 1
    print(f"n = {n:4d}  kappa = {ev[-1]/ev[0]:6.1f}"
          f"  steepest descent {steepest:5d}  CG {cg:3d}")

for k in (5, 10, 20, 40):
    run(k)
