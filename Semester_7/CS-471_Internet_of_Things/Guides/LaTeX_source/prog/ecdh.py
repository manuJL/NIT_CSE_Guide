# ECDH on the toy curve y^2 = x^3 + 2x + 2 (mod 17), G = (5, 1)
P, A = 17, 2

def add(p, q):
    if p is None: return q
    if q is None: return p
    if p[0] == q[0] and (p[1] + q[1]) % P == 0: return None
    if p == q:
        m = (3 * p[0]**2 + A) * pow(2 * p[1], -1, P)
    else:
        m = (q[1] - p[1]) * pow(q[0] - p[0], -1, P)
    x = (m * m - p[0] - q[0]) % P
    return (x, (m * (p[0] - x) - p[1]) % P)

def mul(k, p):
    r = None
    for _ in range(k):          # real code uses double-and-add
        r = add(r, p)
    return r

G = (5, 1)
a, b = 3, 7                     # secret numbers of sensor and gateway
QA, QB = mul(a, G), mul(b, G)   # sent openly
print("2G =", mul(2, G), " QA =", QA, " QB =", QB)
print("shared key:", mul(a, QB), mul(b, QA))
