def dtw(x, y):
    INF = float("inf")
    D = [[INF] * (len(y) + 1) for _ in range(len(x) + 1)]
    D[0][0] = 0
    for i in range(1, len(x) + 1):
        for j in range(1, len(y) + 1):
            cost = abs(x[i-1] - y[j-1])
            D[i][j] = cost + min(D[i-1][j], D[i][j-1], D[i-1][j-1])
    return D[-1][-1]

spoken = [1, 3, 4, 1]
words = {"yes": [1, 3, 3, 4, 1], "no": [2, 2, 4, 4, 3]}
for w, t in words.items():
    print(w, dtw(spoken, t))
