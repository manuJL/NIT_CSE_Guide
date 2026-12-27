import numpy as np

def smooth(a, s):                       # Gaussian filter, first rows, then columns
    r = int(3 * s); x = np.arange(-r, r + 1); g = np.exp(-x**2 / (2 * s * s)); g /= g.sum()
    f = lambda v: np.convolve(np.pad(v, r, mode="edge"), g, "valid")
    return np.apply_along_axis(f, 1, np.apply_along_axis(f, 0, a))

img = np.zeros((40, 40)); img[10:30, 8:28] = 100.0        # a bright square
Iy, Ix = np.gradient(smooth(img, 1.0))
A, B, C = smooth(Ix * Ix, 1.5), smooth(Iy * Iy, 1.5), smooth(Ix * Iy, 1.5)
R = A * B - C * C - 0.05 * (A + B)**2                     # det(M) - k * trace(M)^2

for name, y, x in [("corner", 10, 8), ("edge", 20, 8), ("flat", 20, 18)]:
    M = np.array([[A[y, x], C[y, x]], [C[y, x], B[y, x]]])
    print(name.ljust(7), "eigenvalues", np.linalg.eigvalsh(M).round(1) + 0.0, " R =", round(R[y, x]))
peaks = [(y, x) for y in range(1, 39) for x in range(1, 39)
         if R[y, x] > 0.1 * R.max() and R[y, x] == R[y-1:y+2, x-1:x+2].max()]
print("corners found at (row, column):", peaks)
