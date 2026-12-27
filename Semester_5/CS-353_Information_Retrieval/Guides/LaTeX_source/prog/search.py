import math
docs = {"d1": "shipment of gold arrived in a truck",
        "d2": "shipment of gold damaged in a fire",
        "d3": "delivery of silver arrived in a silver truck"}
query = "gold silver truck"

index = {}                                       # inverted index: term -> {doc: tf}
for name, text in docs.items():
    for term in text.split():
        index.setdefault(term, {}).setdefault(name, 0)
        index[term][name] += 1
idf = {t: math.log10(len(docs) / len(p)) for t, p in index.items()}

def weights(text):
    words = text.split()
    return {t: words.count(t) * idf.get(t, 0) for t in set(words)}

def cosine(a, b):
    dot = sum(w * b.get(t, 0) for t, w in a.items())
    size = lambda v: math.sqrt(sum(w * w for w in v.values()))
    return dot / (size(a) * size(b))

for t in ("gold", "silver", "truck"):
    print(t, index[t], "idf %.3f" % idf[t])
q = weights(query)
for score, name in sorted(((cosine(weights(d), q), n) for n, d in docs.items()), reverse=True):
    print("%s %.3f" % (name, score))
