import random, networkx as nx
random.seed(7)

def greedy(G):                               # heaviest free edge first
    used, total = set(), 0
    for u, v, w in sorted(G.edges(data="w"), key=lambda e: -e[2]):
        if u not in used and v not in used:
            used |= {u, v}; total += w
    return total

def local_heaviest(G):                       # suitor idea: propose
    offer = {v: (0, None) for v in G}        # best offer that v holds
    for start in G:
        u = start
        while u is not None:
            best = max(((G[u][v]["w"], v) for v in G[u]
                        if G[u][v]["w"] > offer[v][0]), default=None)
            if best is None: break
            w, v = best
            loser = offer[v][1]
            offer[v] = (w, u); u = loser     # the loser tries again
    return sum(w for v, (w, u) in offer.items()
               if u is not None and offer[u][1] == v) / 2

worst = 1
for run in range(200):
    G = nx.gnm_random_graph(60, 150, seed=run)
    weights = random.sample(range(1, 10001), 150)      # all different
    for (u, v), w in zip(G.edges, weights): G[u][v]["w"] = w
    best = sum(G[u][v]["w"] for u, v in nx.max_weight_matching(G, weight="w"))
    g, p = greedy(G), local_heaviest(G)
    assert g == p                            # both give the same matching
    worst = min(worst, g / best)
print("200 random graphs, worst greedy / optimum =", round(worst, 3))
