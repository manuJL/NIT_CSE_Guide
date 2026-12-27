"""Runs one program (JSON on stdin) and returns its real output and an optional line trace as JSON.
Input JSON: {"code": str, "stdin": [str,...], "trace": bool, "cwd": str}
Output JSON: {"out": str, "err": str or "", "rows": [...]}  (rows only when trace)
"""
import sys, io, json, os, builtins, traceback, types

req = json.load(sys.stdin)
code, stdin_lines, want_trace = req["code"], list(req.get("stdin", [])), req.get("trace", False)
os.chdir(req.get("cwd", "."))
FN = "program.py"

buf = io.StringIO()
real_stdout = sys.stdout

def fake_input(prompt=""):
    buf.write(str(prompt))
    if not stdin_lines:
        raise EOFError("EOF when reading a line")
    v = stdin_lines.pop(0)
    buf.write(v + "\n")          # echo what the user typed, like a terminal
    return v
builtins.input = fake_input

def short(v):
    try:
        t = type(v)
        if t.__repr__ is object.__repr__:
            r = f"<{t.__name__} object>"
        else:
            r = repr(v)
    except Exception:
        r = "?"
    return r if len(r) <= 60 else r[:57] + "..."

def snap(frame):
    d = frame.f_globals if frame.f_code.co_name == "<module>" else frame.f_locals
    out = {}
    for k, v in list(d.items()):
        if k.startswith("__") or isinstance(v, (types.ModuleType, types.FunctionType, type, types.BuiltinFunctionType)):
            continue
        out[k] = short(v)
    return out

events = []   # dicts: kind, fid, parent, func, line, vars, pos, ret
def local_tr(frame, ev, arg):
    if ev in ("line", "return"):
        events.append(dict(kind=ev, fid=id(frame), parent=id(frame.f_back) if frame.f_back else None,
                           func=frame.f_code.co_name, line=frame.f_lineno, vars=snap(frame),
                           pos=buf.tell(), ret=short(arg) if ev == "return" else None))
    return local_tr
def global_tr(frame, ev, arg):
    if frame.f_code.co_filename == FN:
        return local_tr
    return None

g = {"__name__": "__main__", "__builtins__": builtins}
err = ""
sys.stdout = buf
try:
    c = compile(code, FN, "exec")
    if want_trace:
        sys.settrace(global_tr)
    exec(c, g)
except SystemExit:
    pass
except BaseException as e:
    sys.settrace(None)
    tb = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == FN]
    lines = ["Traceback (most recent call last):"]
    for f in tb:
        where = "<module>" if f.name == "<module>" else f.name
        lines.append(f'  File "program.py", line {f.lineno}, in {where}')
    lines.append(f"{type(e).__name__}: {e}" if str(e) else type(e).__name__)
    err = "\n".join(lines)
finally:
    sys.settrace(None)
    sys.stdout = real_stdout

out = buf.getvalue()
rows = []
if want_trace:
    endpos = len(out)
    cur_row = {}            # frame id -> index of its current row
    def next_same(k, fid):
        for e2 in events[k + 1:]:
            if e2["fid"] == fid:
                return e2
        return None
    for k, e in enumerate(events):
        nxt = events[k + 1] if k + 1 < len(events) else None
        chunk = out[e["pos"]:(nxt["pos"] if nxt else endpos)]
        if e["kind"] == "line":
            ns = next_same(k, e["fid"])
            after = ns["vars"] if ns else e["vars"]
            calls = nxt is not None and nxt["fid"] != e["fid"] and nxt["parent"] == e["fid"]
            rows.append(dict(func=e["func"], line=e["line"], before=e["vars"],
                             after=e["vars"] if calls else after, final=after, out=chunk, ret=None,
                             calls=nxt["func"] if calls else None, cont=False))
            cur_row[e["fid"]] = len(rows) - 1
        else:  # return event
            if e["func"] == "<module>":
                continue
            rows.append(dict(func=e["func"], line=e["line"], before=e["vars"], after=e["vars"], final=None,
                             out="", ret=e["ret"], calls=None, cont=False))
            p = e["parent"]
            if p in cur_row:
                pr = rows[cur_row[p]]
                again = nxt is not None and nxt["parent"] == p and nxt["fid"] != p   # same line calls again
                ns = next_same(k, p)
                newvars = ns["vars"] if ns else pr["final"]
                finished_plain_return = ns is not None and ns["kind"] == "return" and not chunk and not again
                if chunk or (not again and not finished_plain_return):
                    rows.append(dict(func=pr["func"], line=pr["line"], before=pr["before"],
                                     after=pr["before"] if again else newvars, final=None, out=chunk, ret=None,
                                     calls=None, cont=True))
            elif chunk and rows:
                rows[-1]["out"] += chunk
json.dump({"out": out, "err": err, "rows": rows}, real_stdout)
