import math, random
random.seed(1)
E_EL, E_AMP, BITS, N, P = 50e-9, 100e-12, 2000, 100, 0.05
SINK = (50, 175)                                  # outside the field
place = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(N)]

def tx(d): return BITS * (E_EL + E_AMP * d * d)   # send
RX = BITS * E_EL                                  # receive

def run(leach):
    energy, was_head = [0.5] * N, [-99] * N       # 0.5 joule each
    dead_at = []
    r = 0
    while len(dead_at) < N:
        alive = [i for i in range(N) if energy[i] > 0]
        t = P / (1 - P * (r % round(1 / P)))      # LEACH threshold
        heads = [i for i in alive if leach
                 and r // 20 > was_head[i] and random.random() < t]
        for h in heads: was_head[h] = r // 20     # once in 20 rounds
        for i in alive:
            if i in heads:                        # send one joined packet
                energy[i] -= tx(math.dist(place[i], SINK))
            elif heads:
                h = min(heads, key=lambda k: math.dist(place[i], place[k]))
                energy[i] -= tx(math.dist(place[i], place[h]))
                energy[h] -= RX
            else:
                energy[i] -= tx(math.dist(place[i], SINK))
        dead_at += [r] * sum(energy[i] <= 0 for i in alive)
        r += 1
    return dead_at

for name, leach in [("direct", False), ("LEACH", True)]:
    d = run(leach)
    print(f"{name:7s} first node dead: round {d[0]:4d}   half: {d[49]:4d}")
