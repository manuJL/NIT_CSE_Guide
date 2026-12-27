import math, random
random.seed(4)
def f(x, y):                      # many local minima, best: f(1, -2) = 0
    u, v = x - 1, y + 2
    return 20 + u*u + v*v - 10*math.cos(2*math.pi*u) - 10*math.cos(2*math.pi*v)
R = lambda: random.uniform(-5, 5)

def annealing(T=20.0, cool=0.995, steps=4000):
    p = (R(), R()); best = p
    for _ in range(steps):
        q = (p[0] + random.gauss(0, 0.7), p[1] + random.gauss(0, 0.7))
        d = f(*q) - f(*p)
        if d < 0 or random.random() < math.exp(-d / T):
            p = q                 # a worse point is sometimes accepted
        if f(*p) < f(*best): best = p
        T = max(T * cool, 1e-6)
    return best

def genetic(n=40, generations=100):
    P = [(R(), R()) for _ in range(n)]
    pick = lambda: min(random.sample(P, 3), key=lambda p: f(*p))
    for _ in range(generations):
        new = [min(P, key=lambda p: f(*p))]            # keep the best
        while len(new) < n:
            a, b, w = pick(), pick(), random.random()  # selection
            c = [w*a[i] + (1-w)*b[i] for i in (0, 1)]  # crossover
            if random.random() < 0.3:                  # mutation
                c[random.randrange(2)] += random.gauss(0, 0.5)
            new.append(tuple(c))
        P = new
    return min(P, key=lambda p: f(*p))

def swarm(n=30, steps=150, w=0.7, c1=1.5, c2=1.5):
    X = [[R(), R()] for _ in range(n)]; V = [[0, 0] for _ in X]
    own = [x[:] for x in X]; g = min(own, key=lambda p: f(*p))[:]
    for _ in range(steps):
        for i, x in enumerate(X):
            for k in (0, 1):
                V[i][k] = (w*V[i][k] + c1*random.random()*(own[i][k]-x[k])
                                     + c2*random.random()*(g[k]-x[k]))
                x[k] += V[i][k]
            if f(*x) < f(*own[i]): own[i] = x[:]
            if f(*x) < f(*g): g = x[:]
    return g

for name, m in (("annealing", annealing), ("genetic", genetic), ("swarm", swarm)):
    p = m(); print(f"{name:10} x = {p[0]:7.4f}  y = {p[1]:7.4f}  f = {f(*p):.5f}")
