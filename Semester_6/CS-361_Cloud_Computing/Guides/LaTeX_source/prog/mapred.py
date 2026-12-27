from collections import defaultdict

def map_reduce(records, mapper, reducer):
    groups = defaultdict(list)                  # shuffle: collect equal keys
    for key, value in records:
        for k, v in mapper(key, value): groups[k].append(v)
    return {k: reducer(k, v) for k, v in sorted(groups.items())}

# common friends (NIT Hamirpur, CS-461, 2023, Q6)
friends = {"A": "BCD", "B": "ACDE", "C": "ABDE", "D": "ABCE", "E": "BCD"}
def fmap(person, lst):
    for f in lst: yield tuple(sorted((person, f))), set(lst)
def fred(pair, lists): return sorted(set.intersection(*lists))
for pair, common in map_reduce(friends.items(), fmap, fred).items():
    print(pair, "->", common)

# inverted index for hashtags (NIT Hamirpur, CS-703, 2022, Q10)
tweets = {1: "It's not too late to vote. #ElectionDay",
          2: "Midtown polling office seeing a steady flow of voters! #PrimaryDay",
          3: "Today's the day. Be a voter! #ElectionDay", 4: "Happy #PrimaryDay",
          5: "Say NO to corruption & vote! #ElectionDay",
          6: "About to go cast my vote...first time! #ElectionDay"}
def tmap(number, text):
    for w in text.split():
        if w.startswith("#"): yield w, number
print(map_reduce(tweets.items(), tmap, lambda k, v: sorted(v)))
