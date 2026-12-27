import numpy as np

def equalize(img, L):                       # histogram equalization
    h = np.bincount(img.ravel(), minlength=L)
    s = np.floor((L - 1) * np.cumsum(h) / img.size + 0.5).astype(int)
    return s[img], s

def filt(img, func):                        # 3x3 filter, replicate padding
    p = np.pad(img, 1, mode="edge")
    return np.array([[func(p[i:i+3, j:j+3]) for j in range(img.shape[1])]
                     for i in range(img.shape[0])])

a = np.array([[1, 3, 5], [4, 4, 3], [5, 2, 2]])
once, table = equalize(a, 8)
twice, _ = equalize(once, 8)
print("table 0..7 ->", table)
print("once\n", once)
print("second pass changes nothing:", (once == twice).all())

b = np.array([[6, 5, 4, 3], [5, 1, 7, 4], [6, 2, 3, 6], [4, 2, 1, 3]])
print("mean\n", filt(b, np.mean).round(2))
print("median\n", filt(b, np.median).astype(int))
