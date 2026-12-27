INF = float("inf")
edges = [(0,1,5), (0,7,8), (0,4,9), (1,3,15), (1,2,12), (1,7,4), (7,2,7), (7,5,6),
         (4,7,5), (4,5,4), (4,6,20), (5,2,1), (5,6,13), (2,3,3), (2,6,11), (3,6,9)]
n, s = 8, 0
d = [INF] * n
parent = [None] * n
d[s] = 0
for round_ in range(1, n):
    changed = False
    for u, v, w in edges:
        if d[u] + w < d[v]:                 # relax the edge u -> v
            d[v], parent[v] = d[u] + w, u
            changed = True
    print("round", round_, d)
    if not changed:
        break
print("negative cycle:", any(d[u] + w < d[v] for u, v, w in edges))
print("parents:", parent)
