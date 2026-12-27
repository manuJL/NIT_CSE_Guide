"""Solve plane trusses (method of joints as a linear system) and draw TikZ figures.
Writes ../figs/truss_<name>_q.tex (question) and ../figs/truss_<name>_a.tex (answer with forces)."""
import os
from math import hypot, sqrt, atan2, degrees
import numpy as np

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figs')

def fmt(v, nd=2):
    s = f"{v:.{nd}f}".rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s

class Truss:
    def __init__(self, name, nodes, members, supports, loads, scale=1.0, unit='kN', drawsup=None, dims=(), nameoff=None, push=()):
        self.push = push
        self.name, self.nodes, self.members = name, nodes, members
        self.supports, self.loads, self.scale, self.unit = supports, loads, scale, unit
        self.drawsup = drawsup or {}   # node -> ('pin'|'roller', 'down'|'left'|'right')
        self.dims = dims
        self.nameoff = nameoff or {}
        self.solve()

    def solve(self):
        nodes = self.nodes; idx = {n: i for i, n in enumerate(nodes)}
        nm, ns, nj = len(self.members), len(self.supports), len(nodes)
        A = np.zeros((2*nj, nm+ns)); b = np.zeros(2*nj)
        for k, (p, q) in enumerate(self.members):
            (x1, y1), (x2, y2) = nodes[p], nodes[q]; L = hypot(x2-x1, y2-y1)
            c, s = (x2-x1)/L, (y2-y1)/L
            A[2*idx[p], k] += c; A[2*idx[p]+1, k] += s
            A[2*idx[q], k] -= c; A[2*idx[q]+1, k] -= s
        for k, (n, d) in enumerate(self.supports):
            A[2*idx[n]+(0 if d == 'x' else 1), nm+k] = 1
        for n, (fx, fy) in self.loads.items():
            b[2*idx[n]] -= fx; b[2*idx[n]+1] -= fy
        sol = np.linalg.solve(A, b)
        self.F = {m: sol[k] for k, m in enumerate(self.members)}
        self.R = {s: sol[nm+k] for k, s in enumerate(self.supports)}

    def report(self):
        print(f"== {self.name}")
        for (p, q), f in self.F.items():
            nat = 'T' if f > 1e-6 else ('C' if f < -1e-6 else 'zero')
            print(f"   {p}{q}: {abs(f):9.4f} {nat}")
        for (n, d), r in self.R.items():
            print(f"   R{n}{d}: {r:9.4f}")

    def _tikz(self, answer):
        sc = self.scale; P = lambda n: (self.nodes[n][0]*sc, self.nodes[n][1]*sc)
        o = ["\\begin{tikzpicture}[font=\\small\\sffamily]"]
        # supports
        for n, (kind, d) in self.drawsup.items():
            x, y = P(n)
            if d == 'down':
                o.append(f"\\draw[thick,fill=gray!15] ({x:.3f},{y:.3f}) -- ++(-0.22,-0.35) -- ++(0.44,0) -- cycle;")
                if kind == 'roller':
                    o.append(f"\\draw ({x-0.11:.3f},{y-0.41:.3f}) circle (0.055) ({x+0.11:.3f},{y-0.41:.3f}) circle (0.055);")
                    o.append(f"\\fill[pattern=north east lines] ({x-0.32:.3f},{y-0.47:.3f}) rectangle ++(0.64,-0.12);")
                else:
                    o.append(f"\\fill[pattern=north east lines] ({x-0.32:.3f},{y-0.35:.3f}) rectangle ++(0.64,-0.12);")
            else:
                sg = -1 if d == 'left' else 1
                o.append(f"\\draw[thick,fill=gray!15] ({x:.3f},{y:.3f}) -- ++({sg*0.35},0.22) -- ++(0,-0.44) -- cycle;")
                off = 0.35
                if kind == 'roller':
                    o.append(f"\\draw ({x+sg*0.41:.3f},{y+0.11:.3f}) circle (0.055) ({x+sg*0.41:.3f},{y-0.11:.3f}) circle (0.055);")
                    off = 0.47
                o.append(f"\\fill[pattern=north east lines] ({x+sg*off:.3f},{y-0.4:.3f}) rectangle ++({sg*0.12},0.8);")
        # members
        for (p, q) in self.members:
            (x1, y1), (x2, y2) = P(p), P(q)
            if answer:
                f = self.F[(p, q)]
                st = 'tmember' if f > 1e-6 else ('cmember' if f < -1e-6 else 'zmember')
            else:
                st = 'member'
            o.append(f"\\draw[{st}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
        if answer:
            for (p, q) in self.members:
                (x1, y1), (x2, y2) = P(p), P(q); f = self.F[(p, q)]
                nat = 'T' if f > 1e-6 else ('C' if f < -1e-6 else '')
                t = 0.33 if self.unit == 'N' and (p, q) == ('E', 'B') else 0.5
                col = 'tens' if f > 1e-6 else ('comp' if f < -1e-6 else 'gray')
                txt = f"{fmt(abs(f), 0 if self.unit == "N" else 2)} {nat}" if nat else "0"
                o.append(f"\\node[fill=white,inner sep=1pt,font=\\scriptsize\\sffamily\\bfseries,text={col}] at ({x1+(x2-x1)*t:.3f},{y1+(y2-y1)*t:.3f}) {{{txt}}};")
        # joints and names
        cx = sum(P(n)[0] for n in self.nodes)/len(self.nodes); cy = sum(P(n)[1] for n in self.nodes)/len(self.nodes)
        for n in self.nodes:
            x, y = P(n)
            o.append(f"\\node[joint] at ({x:.3f},{y:.3f}) {{}};")
            dx, dy = x-cx, y-cy; L = hypot(dx, dy) or 1
            ox, oy = self.nameoff.get(n, (0.32*dx/L, 0.32*dy/L+0.05))
            o.append(f"\\node[font=\\sffamily\\bfseries] at ({x+ox:.3f},{y+oy:.3f}) {{{n}}};")
        # loads: arrow tail at the joint, pointing in the force direction
        for n, (fx, fy) in self.loads.items():
            x, y = P(n); mag = hypot(fx, fy); ux, uy = fx/mag, fy/mag
            if n in self.push:   # arrow pushes on the joint from outside
                o.append(f"\\draw[-{{Latex[length=2.4mm]}},very thick,red!70!black] ({x-1.0*ux:.3f},{y-1.0*uy:.3f}) -- ({x-0.08*ux:.3f},{y-0.08*uy:.3f});")
                o.append(f"\\node[left,red!70!black,font=\\footnotesize\\sffamily] at ({x-1.0*ux:.3f},{y-1.0*uy:.3f}) {{{fmt(mag)} {self.unit}}};")
                continue
            x1, y1 = x+0.95*ux, y+0.95*uy
            o.append(f"\\draw[-{{Latex[length=2.4mm]}},very thick,red!70!black] ({x+0.1*ux:.3f},{y+0.1*uy:.3f}) -- ({x1:.3f},{y1:.3f});")
            anc = 'below' if uy < -0.5 else ('above' if uy > 0.5 else ('right' if ux > 0 else 'left'))
            o.append(f"\\node[{anc},red!70!black,font=\\footnotesize\\sffamily] at ({x1:.3f},{y1:.3f}) {{{fmt(mag)} {self.unit}}};")
        # dims
        for (p, q, txt, off) in self.dims:
            (x1, y1), (x2, y2) = P(p), P(q)
            o.append(f"\\draw[dim,gray] ($({x1:.3f},{y1:.3f})+{off}$) -- ($({x2:.3f},{y2:.3f})+{off}$) node[midway,fill=white,inner sep=1pt,font=\\scriptsize\\sffamily,text=black] {{{txt}}};")
        if answer:
            # reactions
            for (n, d), r in self.R.items():
                if abs(r) < 1e-6: continue
                x, y = P(n); val = fmt(abs(r), 0 if self.unit == 'N' else 2)
                side = self.drawsup.get(n, ('', 'down'))[1]
                if side != 'down':
                    w = -1 if side == 'left' else 1
                    if d == 'x':
                        near, far = x+w*0.65, x+w*1.5
                        a, b = (far, near) if r*w < 0 else (near, far)
                        o.append(f"\\draw[-{{Latex[length=2mm]}},thick,green!45!black] ({a:.3f},{y:.3f}) -- ({b:.3f},{y:.3f}); \\node[{'left' if w<0 else 'right'},green!45!black,font=\\scriptsize\\sffamily] at ({far:.3f},{y:.3f}) {{{val}}};")
                    else:
                        a, b = (y-1.25, y-0.5) if r > 0 else (y-0.5, y-1.25)
                        o.append(f"\\draw[-{{Latex[length=2mm]}},thick,green!45!black] ({x+w*0.4:.3f},{a:.3f}) -- ({x+w*0.4:.3f},{b:.3f}); \\node[below,green!45!black,font=\\scriptsize\\sffamily] at ({x+w*0.4:.3f},{y-1.25:.3f}) {{{val}}};")
                    continue
                if d == 'y' and r < 0:
                    o.append(f"\\draw[-{{Latex[length=2mm]}},thick,green!45!black] ({x-0.5:.3f},{y-0.3:.3f}) -- ({x-0.5:.3f},{y-1.0:.3f}) node[below,font=\\scriptsize\\sffamily] {{{val}}};")
                    continue
                if d == 'x':
                    sg = 1 if r > 0 else -1
                    o.append(f"\\draw[-{{Latex[length=2mm]}},thick,green!45!black] ({x-sg*1.05:.3f},{y-0.55:.3f}) -- ({x-sg*0.35:.3f},{y-0.55:.3f}) node[{'left' if sg>0 else 'right'},pos=0,font=\\scriptsize\\sffamily] {{{val}}};")
                else:
                    sg = 1 if r > 0 else -1
                    o.append(f"\\draw[-{{Latex[length=2mm]}},thick,green!45!black] ({x+0.5:.3f},{y-sg*1.0:.3f}) -- ({x+0.5:.3f},{y-sg*0.3:.3f}) node[{'below' if sg>0 else 'above'},pos=0,font=\\scriptsize\\sffamily] {{{val}}};")
        o.append("\\end{tikzpicture}")
        return "\n".join(o)

    def write(self):
        for ans, suf in ((False, 'q'), (True, 'a')):
            with open(os.path.join(OUT, f"truss_{self.name}_{suf}.tex"), 'w') as f:
                f.write("% generated by gen_truss.py\n" + self._tikz(ans) + "\n")
        self.report()

s3 = sqrt(3)
TRUSSES = [
    Truss('enddec23', {'A': (0, 0), 'B': (1.5, 1.5*s3), 'C': (4.5, 1.5*s3), 'D': (6, 0), 'E': (3, 0)},
          [('A', 'B'), ('B', 'C'), ('C', 'D'), ('B', 'E'), ('C', 'E'), ('A', 'E'), ('E', 'D')],
          [('A', 'x'), ('A', 'y'), ('D', 'y')], {'B': (0, -2), 'C': (0, -4)}, scale=1.25,
          drawsup={'A': ('pin', 'down'), 'D': ('roller', 'down')}),
    Truss('enddec24', {'A': (0, 0), 'B': (6, 9), 'C': (12, 18), 'D': (12, 9), 'E': (12, 0), 'F': (6, 0)},
          [('A', 'B'), ('B', 'C'), ('B', 'D'), ('B', 'F'), ('B', 'E'), ('A', 'F'), ('F', 'E'), ('E', 'D'), ('D', 'C')],
          [('A', 'x'), ('A', 'y'), ('C', 'x')], {'F': (0, -10), 'D': (12, 0)}, scale=0.42,
          drawsup={'A': ('pin', 'down'), 'C': ('roller', 'right')}),
    Truss('enddec25', {'E': (0, 3), 'A': (0, 0), 'B': (3, 0), 'C': (6, 0), 'D': (3, 3)},
          [('E', 'D'), ('E', 'B'), ('D', 'B'), ('D', 'C'), ('A', 'B'), ('B', 'C')],
          [('E', 'x'), ('E', 'y'), ('A', 'x'), ('A', 'y')], {'D': (0, -20), 'B': (0, -20), 'C': (0, -20)}, scale=1.5, nameoff={'E': (0.1, 0.3), 'A': (0.15, 0.3), 'B': (0.25, 0.22), 'D': (0, 0.3), 'C': (0.3, 0.1)},
          drawsup={'E': ('pin', 'left'), 'A': ('pin', 'left')}),
    Truss('endmay26', {'A': (0, 0), 'B': (2, 0), 'E': (0, 2), 'D': (0, 4), 'C': (1, 2)},
          [('A', 'E'), ('E', 'D'), ('D', 'C'), ('C', 'B'), ('E', 'C'), ('E', 'B')],
          [('A', 'x'), ('A', 'y'), ('B', 'x'), ('B', 'y')], {'D': (600, 0), 'E': (900, 0)}, scale=1.55, unit='N', push=('D', 'E'), nameoff={'A': (0.3, 0.12), 'B': (0.3, 0.12), 'E': (-0.2, 0.25), 'C': (0.3, 0.1)},
          drawsup={'A': ('pin', 'down'), 'B': ('pin', 'down')}),
    Truss('midfeb24', {'D': (0, 0), 'C': (0, 1.5*s3), 'B': (1.5, 1.5*s3), 'A': (3, 0)},
          [('C', 'B'), ('B', 'D'), ('B', 'A'), ('D', 'A')],
          [('C', 'x'), ('C', 'y'), ('D', 'x'), ('D', 'y')], {'A': (0, -15)}, scale=1.5,
          drawsup={'C': ('pin', 'left'), 'D': ('pin', 'left')}),
    Truss('midfeb25', {'A': (0, 0), 'B': (1.5, s3/2), 'C': (3, s3), 'D': (4.5, s3/2), 'E': (6, 0), 'G': (2, 0), 'F': (4, 0)},
          [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E'), ('A', 'G'), ('G', 'F'), ('F', 'E'), ('B', 'G'), ('G', 'C'), ('C', 'F'), ('F', 'D')],
          [('A', 'x'), ('A', 'y'), ('E', 'y')], {'B': (0, -8), 'G': (0, -6), 'F': (0, -12)}, scale=2.0,
          drawsup={'A': ('pin', 'down'), 'E': ('roller', 'down')}),
    Truss('midfeb26', {'G': (0, 0), 'A': (0, 3), 'F': (2, 0), 'E': (4, 0), 'D': (6, 0), 'B': (2, 2), 'C': (4, 1)},
          [('A', 'B'), ('B', 'C'), ('C', 'D'), ('G', 'F'), ('F', 'E'), ('E', 'D'), ('B', 'F'), ('C', 'E'), ('G', 'B'), ('F', 'C')],
          [('A', 'x'), ('A', 'y'), ('G', 'x'), ('G', 'y')], {'F': (0, -20), 'E': (0, -20), 'D': (0, -20)}, scale=1.3,
          drawsup={'A': ('pin', 'left'), 'G': ('pin', 'left')}, nameoff={'G': (0.1, 0.3), 'A': (0.3, 0.15)}),
    # practice twins
    Truss('pr_pratt', {'A': (0, 0), 'B': (2, 2*s3), 'C': (6, 2*s3), 'D': (8, 0), 'E': (4, 0)},
          [('A', 'B'), ('B', 'C'), ('C', 'D'), ('B', 'E'), ('C', 'E'), ('A', 'E'), ('E', 'D')],
          [('A', 'x'), ('A', 'y'), ('D', 'y')], {'B': (0, -3), 'C': (0, -5)}, scale=0.95,
          drawsup={'A': ('pin', 'down'), 'D': ('roller', 'down')}),
    Truss('pr_cant', {'D': (0, 0), 'C': (0, 2*s3), 'B': (2, 2*s3), 'A': (4, 0)},
          [('C', 'B'), ('B', 'D'), ('B', 'A'), ('D', 'A')],
          [('C', 'x'), ('C', 'y'), ('D', 'x'), ('D', 'y')], {'A': (0, -20)}, scale=1.1,
          drawsup={'C': ('pin', 'left'), 'D': ('pin', 'left')}),
    Truss('pr_tower', {'A': (0, 0), 'B': (2, 0), 'E': (0, 2), 'D': (0, 4), 'C': (1, 2)},
          [('A', 'E'), ('E', 'D'), ('D', 'C'), ('C', 'B'), ('E', 'C'), ('E', 'B')],
          [('A', 'x'), ('A', 'y'), ('B', 'x'), ('B', 'y')], {'D': (400, 0), 'E': (800, 0)}, scale=1.55, unit='N', push=('D', 'E'), nameoff={'A': (0.3, 0.12), 'B': (0.3, 0.12), 'E': (-0.2, 0.25), 'C': (0.3, 0.1)},
          drawsup={'A': ('pin', 'down'), 'B': ('pin', 'down')}),
    Truss('pr_roof', {'A': (0, 0), 'B': (1.5, s3/2), 'C': (3, s3), 'D': (4.5, s3/2), 'E': (6, 0), 'G': (2, 0), 'F': (4, 0)},
          [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'E'), ('A', 'G'), ('G', 'F'), ('F', 'E'), ('B', 'G'), ('G', 'C'), ('C', 'F'), ('F', 'D')],
          [('A', 'x'), ('A', 'y'), ('E', 'y')], {'B': (0, -10), 'G': (0, -5), 'F': (0, -10)}, scale=2.0,
          drawsup={'A': ('pin', 'down'), 'E': ('roller', 'down')}),
    Truss('ex_triangle', {'A': (0, 0), 'B': (4, 0), 'C': (2, 2*s3)},
          [('A', 'B'), ('B', 'C'), ('A', 'C')], [('A', 'x'), ('A', 'y'), ('B', 'y')], {'C': (0, -10)}, scale=1.0,
          drawsup={'A': ('pin', 'down'), 'B': ('roller', 'down')}),
]

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for t in TRUSSES:
        t.write()
