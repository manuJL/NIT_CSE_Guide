def egcd(a, b):                      # returns g, x, y with a*x + b*y = g
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y

def inverse(a, n):
    g, x, _ = egcd(a, n)
    return x % n if g == 1 else None

def power(a, e, n):                  # square and multiply
    r = 1
    while e:
        if e & 1:
            r = r * a % n
        a = a * a % n
        e >>= 1
    return r

def crt(pairs):                      # [(remainder, modulus), ...]
    M = 1
    for _, m in pairs:
        M *= m
    return sum(a * (M // m) * inverse(M // m, m) for a, m in pairs) % M

def miller_rabin(n, a):              # True = "probably prime"
    k, q = 0, n - 1
    while q % 2 == 0:
        k, q = k + 1, q // 2
    x = power(a, q, n)
    if x in (1, n - 1):
        return True
    for _ in range(k - 1):
        x = x * x % n
        if x == n - 1:
            return True
    return False

print("inverse of 17 mod 83:", inverse(17, 83))
print("CRT (0,3) (2,5) (6,11):", crt([(0, 3), (2, 5), (6, 11)]))
print("88^7 mod 187:", power(88, 7, 187))
print("29 with base 2:", miller_rabin(29, 2))
print("2047 with base 2 and 3:", miller_rabin(2047, 2), miller_rabin(2047, 3))
d = inverse(107, 160)
print("RSA n=187 e=107: d =", d, " message =", power(6, d, 187))
