import sys
from itertools import groupby
pairs = (line.rstrip("\n").split("\t") for line in sys.stdin)
for word, group in groupby(pairs, key=lambda p: p[0]):
    print(word, sum(int(n) for _, n in group), sep="\t")
