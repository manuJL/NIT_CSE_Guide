"""Preprocessor: turns X.stex into X.tex.
Every block
    %py [id=NAME] [title="..."] [trace] [maxrows=N] [err] [norun] [noout] [hidecode] [input="a|b"] [use=NAME] [outtitle="..."]
    ...python code...
    %end
is RUN with pyrun.py and replaced by a code box, the REAL output box and (with `trace`) a trace table
Step | Line | Variables after the line runs | Output.
A block that raises an exception without the `err` flag stops the build.
Usage: python3 -I pybuild.py file1.stex file2.stex ...
"""
import sys, os, re, json, shlex, subprocess, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
RUNDIR = os.path.join(HERE, ".run")
os.makedirs(RUNDIR, exist_ok=True)
CACHE_F = os.path.join(HERE, ".cache_" + "_".join(os.path.basename(a) for a in sys.argv[1:])[:80] + ".json")
cache = json.load(open(CACHE_F)) if os.path.exists(CACHE_F) else {}
blocks_by_id = {}
problems = []

def run(code, stdin, trace):
    key = hashlib.sha1(json.dumps([code, stdin, trace, 4]).encode()).hexdigest()
    if key in cache:
        return cache[key]
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "pyrun.py")],
                       input=json.dumps({"code": code, "stdin": stdin, "trace": trace, "cwd": RUNDIR}),
                       capture_output=True, text=True, timeout=30)
    if r.returncode != 0:
        raise RuntimeError("runner crashed: " + r.stderr[-800:])
    res = json.loads(r.stdout)
    cache[key] = res
    return res

TEXMAP = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "$": r"\$", "&": r"\&", "#": r"\#",
          "^": r"\textasciicircum{}", "_": r"\_", "%": r"\%", "~": r"\textasciitilde{}", " ": r"\ ",
          "'": r"\textquotesingle{}", "`": r"\textasciigrave{}", "-": r"-{}", "<": r"\textless{}", ">": r"\textgreater{}"}
def tex(s):
    return "".join(TEXMAP.get(ch, ch) for ch in s)
def tt(s):
    return r"\texttt{" + tex(s) + "}"

CODELINES = []
HIDE = set()
def varcell(row, prefix_len):
    parts = []
    ln = row["line"] - prefix_len
    srcl = CODELINES[ln - 1].strip() if 0 < ln <= len(CODELINES) else ""
    if row["ret"] is None and not row.get("cont") and (srcl.startswith("def ") or srcl.startswith("class ")):
        name = re.match(r"(?:def|class)\s+(\w+)", srcl)
        what = "function" if srcl.startswith("def") else "class"
        return r"\textit{defines the " + what + " }" + tt(name.group(1) if name else "?") + r"\textit{; its body runs only when it is called}" if what == "function" else r"\textit{defines the class }" + tt(name.group(1) if name else "?")
    if row["ret"] is not None:
        return r"\textit{" + tex(row["func"]) + r" returns } " + tt(row["ret"])
    for k, v in row["after"].items():
        if k in HIDE:
            continue
        s = tt(f"{k} = {v}")
        if row["before"].get(k) != v:
            s = r"\chg{" + s + "}"
        parts.append(s)
    body = ", ".join(parts) if parts else r"\textit{(no variables yet)}"
    if row.get("calls"):
        body += r" \textit{(calls " + tex(row["calls"]) + r"() now; this line finishes later)}"
    if row.get("cont"):
        body = r"\textit{back from the call:} " + body
    if row["func"] != "<module>":
        body = r"\textit{in " + tex(row["func"]) + r"():} " + body
    return body

def outcell(s):
    if not s:
        return ""
    lines = s.rstrip("\n").split("\n")
    return r"\newline ".join(tt(l) if l else r"\textit{(empty line)}" for l in lines)

def trace_table(rows, prefix_len, maxrows):
    out = [r"\begin{tracetab}"]
    shown = rows
    cut = None
    if len(rows) > maxrows:
        shown = rows[:maxrows - 2]
        cut = len(rows) - maxrows
    def emit(i, r):
        ln = r["line"] - prefix_len
        lns = str(ln) if ln > 0 else "earlier"
        out.append(f"{i} & {lns} & {varcell(r, prefix_len)} & {outcell(r['out'])}" + r"\\")
    for i, r in enumerate(shown, 1):
        emit(i, r)
    if cut:
        out.append(r"\multicolumn{4}{c}{\textit{\dots\ " + str(cut) + r" more steps of the same pattern \dots}}\\")
        for i, r in enumerate(rows[-2:], len(rows) - 1):
            emit(i, r)
    out.append(r"\end{tracetab}")
    return "\n".join(out)

def process(path):
    src = open(path).read().split("\n")
    out, i = [], 0
    while i < len(src):
        line = src[i]
        if line.startswith("%py") and (len(line) == 3 or line[3] == " "):
            opts = {}
            for tok in shlex.split(line[3:]):
                if "=" in tok:
                    k, v = tok.split("=", 1); opts[k] = v
                else:
                    opts[tok] = True
            j = i + 1
            body = []
            while src[j] != "%end":
                body.append(src[j]); j += 1
            code = "\n".join(body).rstrip() + "\n"
            where = f"{os.path.basename(path)}:{i+1}"
            if "id" in opts:
                blocks_by_id[opts["id"]] = code
            prefix = ""
            if "use" in opts:
                for u in opts["use"].split(","):
                    prefix += blocks_by_id[u]
            plen = prefix.count("\n")
            if any(ord(ch) > 126 for ch in code):
                problems.append(f"{where}: non-ASCII character in code")
            title = opts.get("title", "Program")
            if "hidecode" not in opts:
                out.append(r"\begin{pycode}{" + title + "}")
                out.extend(code.rstrip("\n").split("\n"))
                out.append(r"\end{pycode}")
            if "norun" not in opts:
                stdin = opts["input"].split("|") if "input" in opts else []
                res = run(prefix + code, stdin, bool(opts.get("trace")))
                if res["err"] and "err" not in opts:
                    problems.append(f"{where}: UNEXPECTED ERROR\n{res['err']}")
                if "err" in opts and not res["err"]:
                    problems.append(f"{where}: expected an error but none happened")
                shown = res["out"] + (res["err"] + "\n" if res["err"] else "")
                if any(ord(ch) > 126 for ch in shown):
                    problems.append(f"{where}: non-ASCII character in output")
                if "noout" not in opts:
                    otitle = opts.get("outtitle", "Output (real run)" + (", user input shown after the prompt" if stdin else ""))
                    if shown.strip() == "":
                        out.append(r"\begin{pyout}{" + otitle + "}")
                        out.append("(nothing is printed)")
                        out.append(r"\end{pyout}")
                    else:
                        out.append(r"\begin{pyout}{" + otitle + "}")
                        out.extend(shown.rstrip("\n").split("\n"))
                        out.append(r"\end{pyout}")
                if opts.get("trace"):
                    CODELINES[:] = (prefix + code).split("\n")[plen:]
                    HIDE.clear(); HIDE.update(opts.get("hide", "").split(","))
                    out.append(trace_table(res["rows"], plen, int(opts.get("maxrows", 40))))
            i = j + 1
            continue
        out.append(line)
        i += 1
    dst = path[:-5] + ".tex"
    open(dst, "w").write("\n".join(out))

for p in sys.argv[1:]:
    process(p)
json.dump(cache, open(CACHE_F, "w"))
if problems:
    print("PROBLEMS:\n" + "\n".join(problems))
    sys.exit(1)
print("ok:", ", ".join(os.path.basename(p) for p in sys.argv[1:]))
