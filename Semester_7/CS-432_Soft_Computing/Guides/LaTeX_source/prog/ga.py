import random
random.seed(7)
N, BITS, PC, PM = 6, 5, 0.8, 0.05
fit = lambda s: int(s, 2) ** 2

def select(pop):                       # roulette wheel
    return random.choices(pop, [fit(s) + 1 for s in pop])[0]

def cross(a, b):                       # one point
    if random.random() > PC: return a, b
    k = random.randint(1, BITS - 1)
    return a[:k] + b[k:], b[:k] + a[k:]

def mutate(s):
    return "".join(str(1 - int(c)) if random.random() < PM else c
                   for c in s)

pop = [format(random.randrange(32), "05b") for _ in range(N)]
for g in range(6):
    best = max(pop, key=fit)
    print(g, "best x =", int(best, 2), " mean f =",
          round(sum(map(fit, pop)) / N, 1))
    new = [best]                       # elitism: keep the best
    while len(new) < N:
        new += map(mutate, cross(select(pop), select(pop)))
    pop = new[:N]
