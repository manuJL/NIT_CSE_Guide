from collections import defaultdict
F = dict(A="BCD", B="ACDE", C="ABDE", D="ABCE", E="BCD")

def mapper(person, friends):
    for f in friends:                  # key = the pair, sorted
        yield tuple(sorted((person, f))), set(friends)

groups = defaultdict(list)             # shuffle and sort
for p, fr in F.items():
    for k, v in mapper(p, fr):
        groups[k].append(v)

for k in sorted(groups):               # reducer: common part
    print("".join(k) + ":", *sorted(set.intersection(*groups[k])))
