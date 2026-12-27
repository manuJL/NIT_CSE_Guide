import random
random.seed(3)

def luby(adj):
    alive, chosen, rounds = set(adj), set(), 0
    while alive:
        rounds += 1
        r = {v: random.random() for v in alive}         # all in parallel
        win = {v for v in alive
               if all(r[v] < r[u] for u in adj[v] if u in alive)}
        chosen |= win
        alive -= win | {u for v in win for u in adj[v]}
    return chosen, rounds

for n in (100, 1000, 10000, 100000):
    adj = {v: set() for v in range(n)}
    for _ in range(5 * n):                              # about 10 per node
        a, b = random.sample(range(n), 2)
        adj[a].add(b); adj[b].add(a)
    s, rounds = luby(adj)
    assert all(not (adj[v] & s) for v in s)             # independent
    assert all(v in s or adj[v] & s for v in adj)       # maximal
    print(f"n = {n:6d}   set {len(s):6d}   rounds {rounds}")
