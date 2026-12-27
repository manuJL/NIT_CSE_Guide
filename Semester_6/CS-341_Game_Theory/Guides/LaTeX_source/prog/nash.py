from itertools import permutations
# 1. pure Nash equilibria of a table game[row][column] = (payoff 1, payoff 2)
def pure(game, rows, cols):
    for i, r in enumerate(rows):
        for j, c in enumerate(cols):
            if game[i][j][0] == max(game[k][j][0] for k in range(len(rows))) and \
               game[i][j][1] == max(game[i][k][1] for k in range(len(cols))):
                print("  Nash:", r, c, game[i][j])

print("Two traders, simultaneous (Dec 2022)")
pure([[(1, 1), (3, 2)], [(2, 4), (4, 3)]], "AP", "AP")
print("Two cars (Dec 2022)")
pure([[(-4, -4), (3, -1), (3, -1)], [(-1, 3), (0, 0), (-4, -4)],
      [(-1, 3), (-4, -4), (0, 0)]], "SLR", "SLR")

# 2. Shapley value of a voting game
def shapley(votes, quota, prize):
    n, x, orders = len(votes), [0] * len(votes), list(permutations(range(len(votes))))
    for o in orders:
        total = 0
        for p in o:
            if total < quota <= total + votes[p]: x[p] += prize
            total += votes[p]
    return [round(v / len(orders), 2) for v in x]
print("Parliament (Dec 2019), 55 votes:", shapley([45, 25, 15, 15], 55, 100))
print("Parliament (Dec 2019), 80 votes:", shapley([45, 25, 15, 15], 80, 100))
