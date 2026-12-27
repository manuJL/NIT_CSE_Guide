import random
random.seed(7)
fitness = lambda x: x * x
population = [13, 24, 8, 19]                     # 01101  11000  01000  10011
for generation in range(1, 5):
    weights = [fitness(x) for x in population]
    parents = random.choices(population, weights, k=4)         # roulette wheel
    children = []
    for a, b in (parents[:2], parents[2:]):
        cut = random.randint(1, 4)               # one-point crossover
        mask = (1 << cut) - 1
        children += [(a & ~mask) | (b & mask), (b & ~mask) | (a & mask)]
    for i in range(4):
        for bit in range(5):
            if random.random() < 0.05: children[i] ^= 1 << bit   # mutation
    population = children
    print("generation", generation, [format(x, "05b") for x in population], population,
          " best f =", max(map(fitness, population)))
