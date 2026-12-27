import heapq
roads = """Lugoj Timisoara 111, Lugoj Mehadia 70, Mehadia Drobeta 75, Drobeta Craiova 120,
Craiova Rimnicu 146, Craiova Pitesti 138, Rimnicu Pitesti 97, Rimnicu Sibiu 80, Sibiu Fagaras 99,
Fagaras Bucharest 211, Pitesti Bucharest 101, Timisoara Arad 118, Arad Sibiu 140"""
h = dict(Arad=366, Bucharest=0, Craiova=160, Drobeta=242, Fagaras=176, Lugoj=244, Mehadia=241,
         Pitesti=100, Rimnicu=193, Sibiu=253, Timisoara=329)
graph = {}
for line in roads.replace("\n", " ").split(","):
    a, b, d = line.split()
    graph.setdefault(a, {})[b] = graph.setdefault(b, {})[a] = int(d)

def astar(start, goal):
    open_list, closed = [(h[start], 0, start, [start])], set()
    while open_list:
        f, g, city, path = heapq.heappop(open_list)      # smallest f first
        if city in closed: continue
        closed.add(city)
        print(f"{city:10} g={g:3}  h={h[city]:3}  f={f:3}")
        if city == goal: return g, path
        for nxt, d in graph[city].items():
            if nxt not in closed:
                heapq.heappush(open_list, (g + d + h[nxt], g + d, nxt, path + [nxt]))

cost, path = astar("Lugoj", "Bucharest")
print("cost", cost, ":", " - ".join(path))
