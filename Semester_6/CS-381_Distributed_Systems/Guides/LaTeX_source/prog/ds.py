# Lamport and vector clocks: give the events in order, the program does the counting
def run(events, names):
    n = len(names)
    L, V, msg = dict.fromkeys(names, 0), {p: [0]*n for p in names}, {}
    for p, kind, m in events:
        i = names.index(p)
        if kind == "recv":
            lt, vt = msg[m]
            L[p] = max(L[p], lt)
            V[p] = [max(a, b) for a, b in zip(V[p], vt)]
        L[p] += 1
        V[p][i] += 1
        if kind == "send": msg[m] = (L[p], V[p][:])
        print(p, kind, m, "Lamport", L[p], "vector", V[p])

print("Lamport question, May 2022")
run([("A","send","M1"), ("C","send","M2"), ("B","recv","M2"), ("B","recv","M1"),
     ("B","send","M3"), ("B","send","M4"), ("C","recv","M3"), ("C","send","M5"),
     ("A","recv","M5"), ("A","send","M6"), ("B","recv","M6"), ("B","send","M7"),
     ("A","recv","M7"), ("A","recv","M4")], ["A","B","C"])
print("Vector clock question, May 2022")
run([("P1","send","u"), ("P2","send","v"), ("P3","recv","u"), ("P3","send","w"),
     ("P1","send","x"), ("P2","recv","x"), ("P2","recv","w"), ("P2","send","y"),
     ("P1","recv","y"), ("P3","recv","v")], ["P1","P2","P3"])
