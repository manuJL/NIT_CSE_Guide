from collections import deque
cap = {"s": {"a": 10, "b": 10}, "a": {"b": 4, "c": 8}, "b": {"c": 2, "t": 7}, "c": {"t": 10}, "t": {}}
for u in list(cap):                          # add the backward edges with 0
    for v in list(cap[u]):
        cap[v].setdefault(u, 0)
flow = 0
while True:
    parent, queue = {"s": None}, deque("s")  # BFS: the shortest augmenting path
    while queue:
        u = queue.popleft()
        for v in cap[u]:
            if v not in parent and cap[u][v] > 0:
                parent[v] = u
                queue.append(v)
    if "t" not in parent:
        break
    path, v = [], "t"
    while parent[v]:
        path.append((parent[v], v))
        v = parent[v]
    push = min(cap[u][v] for u, v in path)
    for u, v in path:
        cap[u][v] -= push
        cap[v][u] += push
    flow += push
    print("path", "-".join(["s"] + [v for u, v in reversed(path)]), " push", push, " flow", flow)
print("maximum flow", flow, "  min cut: S =", sorted(parent))
