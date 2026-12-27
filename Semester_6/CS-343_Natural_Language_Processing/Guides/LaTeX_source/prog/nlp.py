import math
from collections import Counter

# 1. bigram model with add-1 smoothing (NIT Hamirpur, CS-653, Dec 2020, Q2b)
text = ["Chinese Beijing Chinese", "Chinese Chinese Shanghai", "Chinese Macao", "Tokyo Japan Chinese"]
uni, bi = Counter(), Counter()
for s in text:
    w = ["<s>"] + s.split() + ["</s>"]
    uni.update(w[:-1]); bi.update(zip(w, w[1:]))
V = len(set(" ".join(text).split())) + 1                 # 6 words and </s>
p, w = 1, "<s> Chinese Chinese Chinese Tokyo Japan </s>".split()
for a, b in zip(w, w[1:]):
    p *= (bi[a, b] + 1) / (uni[a] + V)
    print(f"P({b}|{a}) = ({bi[a,b]}+1)/({uni[a]}+{V})")
print("P(sentence) = %.3g" % p)

# 2. minimum edit distance (SVNIT, CS-324, May 2022, Q2a)
def dist(s, t, sub=2):
    d = list(range(len(t) + 1))
    for i, a in enumerate(s, 1):
        old, d[0] = d[0], i
        for j, b in enumerate(t, 1):
            old, d[j] = d[j], min(d[j] + 1, d[j-1] + 1, old + (a != b) * sub)
    return d[-1]
print("drive-brief", dist("drive", "brief"), " drive-divers", dist("drive", "divers"))

# 3. kappa (NIT Hamirpur, CS-653, Dec 2020, Q5b); A = accept, W = waiting list, R = reject
a = "W W A R R W W A W R R R R R W A W R W A W W A R A".split()
b = "A A R R R A A W W R A R A R A A R A A A W R A R A".split()
n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
pe = sum(a.count(c) * b.count(c) for c in "AWR") / n**2
print(Counter(zip(a, b))); print("po =", po, " pe =", round(pe, 4), " kappa =", round((po - pe) / (1 - pe), 3))
