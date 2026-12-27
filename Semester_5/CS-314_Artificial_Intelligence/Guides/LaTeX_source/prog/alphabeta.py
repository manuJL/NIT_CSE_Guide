INF = float("inf")

def alphabeta(node, maximising, alpha=-INF, beta=INF):
    if not isinstance(node, list):              # a leaf: its value is known
        visited.append(node)
        return node
    value = -INF if maximising else INF
    for child in node:
        v = alphabeta(child, not maximising, alpha, beta)
        if maximising:
            value = max(value, v); alpha = max(alpha, value)
        else:
            value = min(value, v); beta = min(beta, value)
        if alpha >= beta:                       # the other player will never come here
            break
    return value

trees = {
    "CSE-413(d), Dec 2019, Q4": [[[6, 5], [8, 10]], [[2, 1], [15, 18]]],
    "CS-411, 21 Nov 2023, Q3 ": [[[4, 3], [6, 2]], [[2, 1], [9, 5], [3, 1]], [[5, 4], [7, 5]]],
    "CS-411, 1 Dec 2023, Q1c ": [[[2, 3], [8, 5], [7, 6]], [[0, 1], [5, 2]], [[8, 4], [10, 2]]],
}
for name, tree in trees.items():
    visited = []
    print(name, " value", alphabeta(tree, True), " leaves visited:", visited)
