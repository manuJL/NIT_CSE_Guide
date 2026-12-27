from itertools import combinations
from math import log2
from collections import Counter

def apriori(baskets, min_count):
    items = sorted({i for b in baskets for i in b})
    frequent, k = {}, 1
    level = [(i,) for i in items]
    while level:
        count = {c: sum(set(c) <= set(b) for b in baskets) for c in level}
        good = {c: n for c, n in count.items() if n >= min_count}
        frequent.update(good)
        k += 1
        rest = sorted({i for c in good for i in c})
        level = [c for c in combinations(rest, k)           # join and prune
                 if all(s in good for s in combinations(c, k - 1))]
    return frequent

def info(labels):
    n = len(labels)
    return sum(-c / n * log2(c / n) for c in Counter(labels).values())

def gain(rows, column):                                    # class = last column
    total = info([r[-1] for r in rows])
    for value in {r[column] for r in rows}:
        part = [r[-1] for r in rows if r[column] == value]
        total -= len(part) / len(rows) * info(part)
    return total

T = ["123", "234", "45", "124", "1235", "1234"]            # Hamirpur, May 2023
for s, n in apriori(T, 3).items():
    print("".join(s), n, end="; ")
days = """S H H W N,C H H W Y,S M N S Y,C M H S Y,R M H S N,
R C N S N,R M H W Y,S H H S N,C H N W Y,R M H S N"""       # weather table
rows = [r.split() for r in days.split(",")]
print()
for i, name in enumerate(["Weather", "Temperature", "Humidity", "Wind"]):
    print(name, round(gain(rows, i), 3))
