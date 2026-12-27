from fractions import Fraction as F

def dot(a, b): return sum(x * y for x, y in zip(a, b))

def lll(B, delta=F(3, 4)):
    B, n, k = [list(b) for b in B], len(B), 1
    def gram_schmidt():
        S, mu = [], [[F(0)] * n for _ in range(n)]
        for i in range(n):
            s = [F(x) for x in B[i]]
            for j in range(i):
                mu[i][j] = dot(B[i], S[j]) / dot(S[j], S[j])
                s = [x - mu[i][j] * y for x, y in zip(s, S[j])]
            S.append(s)
        return S, mu
    S, mu = gram_schmidt()
    while k < n:
        for j in range(k - 1, -1, -1):            # shorten b_k
            q = round(mu[k][j])
            if q:
                B[k] = [x - q * y for x, y in zip(B[k], B[j])]
                S, mu = gram_schmidt()
        if dot(S[k], S[k]) >= (delta - mu[k][k-1] ** 2) * dot(S[k-1], S[k-1]):
            k += 1                                # Lovasz condition holds
        else:
            B[k], B[k-1] = B[k-1], B[k]           # swap, one step back
            S, mu = gram_schmidt(); k = max(k - 1, 1)
    return B

print(lll([[4, 5], [9, 12]]))

a, target = [4182, 7015, 2953, 9641, 5327, 8110], 4182 + 2953 + 5327
rows = [[int(i == j) for j in range(6)] + [100 * a[i]] for i in range(6)]
rows.append([0] * 6 + [-100 * target])
for v in lll(rows):
    if v[6] == 0 and (set(v[:6]) <= {0, 1} or set(v[:6]) <= {0, -1}):
        print("found:", [a[i] for i in range(6) if v[i]], "sum", target)
