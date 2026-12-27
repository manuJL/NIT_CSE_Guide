# Sarsa and Q-learning on the "cliff walk" of Sutton and Barto
import random, statistics
R, C, start, goal = 4, 12, (3, 0), (3, 11)
moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]          # up, down, left, right
def step(s, a):
    r = min(max(s[0] + moves[a][0], 0), R - 1)
    c = min(max(s[1] + moves[a][1], 0), C - 1)
    if r == 3 and 0 < c < 11: return start, -100     # fell into the cliff
    return (r, c), -1
def choose(Q, s, eps):
    if random.random() < eps: return random.randrange(4)
    m = max(Q[s]); return random.choice([a for a in range(4) if Q[s][a] == m])
def learn(method, episodes=500, alpha=0.5, eps=0.1):
    Q = {(r, c): [0.0] * 4 for r in range(R) for c in range(C)}
    last = 0
    for e in range(episodes):
        s, total = start, 0
        a = choose(Q, s, eps)
        while s != goal:
            s2, r = step(s, a); total += r
            a2 = choose(Q, s2, eps)
            if s2 == goal:        target = r
            elif method == "Sarsa": target = r + Q[s2][a2]       # action really taken
            else:                 target = r + max(Q[s2])       # best action
            Q[s][a] += alpha * (target - Q[s][a])
            s, a = s2, a2
        if e >= episodes - 100: last += total
    s, path = start, 0                                # now without exploring
    while s != goal and path < 100:
        s, _ = step(s, Q[s].index(max(Q[s]))); path += 1
    return last / 100, path
random.seed(1)
for m in ("Sarsa", "Q-learning"):
    runs = [learn(m) for _ in range(30)]
    print("%-11s reward per episode while learning %6.1f   greedy path (median) %d steps"
          % (m, sum(x[0] for x in runs) / 30, statistics.median(x[1] for x in runs)))
