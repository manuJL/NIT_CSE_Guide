# value iteration: 4 x 4 grid, goal in the lower right corner,
# every step costs 1, a step into the wall leaves you where you are
N, goal, gamma = 4, (3, 3), 1.0
moves = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
def step(s, a):
    r, c = s[0] + moves[a][0], s[1] + moves[a][1]
    return (r, c) if 0 <= r < N and 0 <= c < N else s
S = [(r, c) for r in range(N) for c in range(N)]
V = {s: 0.0 for s in S}
sweep = 0
while True:
    sweep += 1
    new = {s: 0.0 if s == goal else
           max(-1 + gamma * V[step(s, a)] for a in moves) for s in S}
    change = max(abs(new[s] - V[s]) for s in S)
    V = new
    if change < 1e-9: break
print("sweeps:", sweep)
for r in range(N):
    line = ""
    for c in range(N):
        s = (r, c)
        best = "G" if s == goal else max(moves, key=lambda a: V[step(s, a)])
        line += "%4d %s" % (V[s], best)
    print(line)
