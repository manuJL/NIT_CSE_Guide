def cocomo(kloc, a, b, c=2.5, d=0.38):
    effort = a * kloc ** b            # person-months
    time = c * effort ** d            # months
    return effort, time, effort / time

def critical_path(tasks):             # name: (duration, predecessors)
    es, ef, ls, lf = {}, {}, {}, {}
    for t, (dur, pre) in tasks.items():               # forward pass
        es[t] = max([ef[p] for p in pre], default=0)
        ef[t] = es[t] + dur
    end = max(ef.values())
    for t in reversed(list(tasks)):                   # backward pass
        after = [ls[s] for s in tasks if t in tasks[s][1]]
        lf[t] = min(after, default=end)
        ls[t] = lf[t] - tasks[t][0]
    return end, {t: (es[t], ef[t], ls[t], lf[t], ls[t] - es[t]) for t in tasks}

for name, a, b, d in [("organic", 2.4, 1.05, .38),
                      ("semi-detached", 3.0, 1.12, .35),
                      ("embedded", 3.6, 1.20, .32)]:
    e, t, n = cocomo(400, a, b, 2.5, d)
    print(f"{name:14} effort {e:7.1f} PM  time {t:5.1f} months  staff {n:5.1f}")

end, table = critical_path({"A": (5, ""), "B": (4, "A"), "C": (5, "A"),
                            "D": (6, "B"), "E": (3, "C"), "F": (4, "DE")})
print("project length", end, "  (ES, EF, LS, LF, float)")
for t, row in table.items():
    print(t, row, "critical" if row[4] == 0 else "")
