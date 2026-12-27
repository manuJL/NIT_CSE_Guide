"""Generate TikZ loading + SFD + BMD figures for every beam numerical.
Run: python3 -I gen_beams.py  (writes ../figs/beam_<name>.tex and prints a value table)
Sign convention: upward forces on the left part give positive shear; sagging moment positive
(drawn above the base line)."""
import os, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figs')

def fmt(v, nd=2):
    if abs(v) < 5e-10:
        v = 0.0
    s = f"{v:.{nd}f}".rstrip('0').rstrip('.')
    if s == '-0':
        s = '0'
    return s

class Beam:
    def __init__(self, name, L, kind='ss', xa=0.0, xb=None, pts=(), udl=(), uvl=(), names=None,
                 scale_w=13.0, show_zero=True, sf_h=1.25, bm_h=1.45, unit='kN', munit='kN\\,m'):
        self.name, self.L, self.kind = name, L, kind
        self.xa = xa; self.xb = L if xb is None else xb
        self.pts, self.udl, self.uvl = list(pts), list(udl), list(uvl)
        self.names = names or {}
        self.sx = scale_w / L
        self.sf_h, self.bm_h = sf_h, bm_h
        self.show_zero = show_zero
        self.unit, self.munit = unit, munit
        self.solve()

    # total load and its moment about point 'about' (clockwise positive for loads to the right)
    def _loads(self, about):
        F = sum(P for x, P in self.pts) + sum(w*(b-a) for a, b, w in self.udl)
        M = sum(P*(x-about) for x, P in self.pts) + sum(w*(b-a)*((a+b)/2-about) for a, b, w in self.udl)
        for a, b, w0, w1 in self.uvl:
            Fu = (w0+w1)/2*(b-a); xc = a+(b-a)*(w0+2*w1)/(3*(w0+w1))
            F += Fu; M += Fu*(xc-about)
        return F, M

    def solve(self):
        if self.kind == 'ss':
            F, M = self._loads(self.xa)
            self.RB = M/(self.xb-self.xa); self.RA = F-self.RB; self.MA = 0.0
        else:  # cantilever fixed at x=0
            F, M = self._loads(0.0)
            self.RA = F; self.RB = 0.0; self.MA = -M  # hogging moment at the wall

    def V(self, x):
        v = 0.0
        if x >= self.xa: v += self.RA
        if self.kind == 'ss' and x >= self.xb: v += self.RB
        v -= sum(P for xp, P in self.pts if xp <= x)
        for a, b, w in self.udl:
            if x > a: v -= w*(min(x, b)-a)
        for a, b, w0, w1 in self.uvl:
            if x > a:
                t = min(x, b)-a; v -= w0*t+(w1-w0)/(b-a)*t*t/2
        return v

    def M(self, x):
        m = self.MA if self.kind == 'cant' else 0.0
        if x > self.xa: m += self.RA*(x-self.xa)
        if self.kind == 'ss' and x > self.xb: m += self.RB*(x-self.xb)
        m -= sum(P*(x-xp) for xp, P in self.pts if xp < x)
        for a, b, w in self.udl:
            if x > a:
                t = min(x, b)-a; m -= w*t*(x-a-t/2)
        for a, b, w0, w1 in self.uvl:
            if x > a:
                t = min(x, b)-a; k = (w1-w0)/(b-a)
                m -= w0*t*(x-a-t/2)+k*t*t/2*(x-a-2*t/3)
        return m

    def keyxs(self):
        xs = {0.0, self.L, self.xa, self.xb}
        for x, P in self.pts: xs.add(x)
        for a, b, *r in self.udl + self.uvl: xs.add(a); xs.add(b)
        return sorted(xs)

    def zero_shear(self):
        """Points inside a distributed load where the shear passes through zero."""
        res = []; N = 20000; e = 1e-9
        last = None; lastx = 0.0
        for i in range(0, N+1):
            x = self.L*i/N
            v = self.V(min(max(x, e), self.L-e))
            if abs(v) < 1e-9:
                continue
            sgn = v > 0
            if last is not None and sgn != last:
                lo, hi = lastx, x
                for _ in range(80):
                    mid = (lo+hi)/2
                    vm = self.V(mid)
                    if abs(vm) < 1e-12: lo = hi = mid; break
                    if (vm > 0) == last: lo = mid
                    else: hi = mid
                xz = (lo+hi)/2
                # a real zero (continuous): shear just left and right have opposite signs and are small
                if abs(self.V(xz-1e-6)) < 1e-3 and abs(self.V(xz+1e-6)) < 1e-3 and \
                        min(abs(xz-k) for k in self.keyxs()) > 1e-3 and \
                        self.V(xz-1e-3)*self.V(xz+1e-3) < 0:
                    res.append(xz)
            last = sgn; lastx = x
        return res

    def report(self):
        print(f"== {self.name}: RA={self.RA:.4f} RB={self.RB:.4f} MA={self.MA:.4f}")
        for x in self.keyxs():
            print(f"   x={x:6.3f} V-={self.V(x-1e-9):9.4f} V+={self.V(x+1e-9):9.4f} M={self.M(x):9.4f}")
        for xz in self.zero_shear():
            print(f"   zero shear at x={xz:.4f}  M={self.M(xz):.4f}")
        xs = [self.L*i/4000 for i in range(4001)]
        Ms = [self.M(x) for x in xs]
        i = max(range(len(Ms)), key=lambda k: abs(Ms[k]))
        print(f"   max|M|={Ms[i]:.4f} at {xs[i]:.3f}")

    # ------------------------------------------------------------------ TikZ
    def tikz(self):
        sx = self.sx; L = self.L; out = []
        X = lambda x: f"{x*sx:.3f}"
        out.append("\\begin{tikzpicture}[font=\\small\\sffamily]")
        # ---------------- loading diagram
        out.append(f"\\fill[gray!25,draw=black,thick] (0,0) rectangle ({X(L)},0.22);")
        # distributed loads
        top = 0.22
        for a, b, w in self.udl:
            hh = 0.55
            out.append(f"\\draw[red!70!black] ({X(a)},{top+hh:.3f}) -- ({X(b)},{top+hh:.3f});")
            n = max(2, int(round((b-a)*sx/0.35)))
            for i in range(n+1):
                xx = a+(b-a)*i/n
                out.append(f"\\draw[-{{Latex[length=1.4mm]}},red!70!black] ({X(xx)},{top+hh:.3f}) -- ({X(xx)},{top:.3f});")
            xm = (a+b)/2
            if any(abs((xp-xm)*sx) < 1.3 for xp, P in self.pts):
                cands = [a+(b-a)*f for f in (0.25, 0.75, 0.15, 0.85)]
                cands.sort(key=lambda c: -min([abs((xp-c)*sx) for xp, P in self.pts] or [9]))
                xm = cands[0]
            out.append(f"\\node[red!70!black,above,fill=white,inner sep=1pt] at ({X(xm)},{top+hh:.3f}) {{${fmt(w)}$ {self.unit}/m}};")
        for a, b, w0, w1 in self.uvl:
            hmax = 0.8; wm = max(w0, w1)
            h0 = hmax*w0/wm; h1 = hmax*w1/wm
            out.append(f"\\draw[red!70!black] ({X(a)},{top+h0:.3f}) -- ({X(b)},{top+h1:.3f});")
            n = max(3, int(round((b-a)*sx/0.35)))
            for i in range(n+1):
                xx = a+(b-a)*i/n; hh = h0+(h1-h0)*i/n
                if hh > 0.08:
                    out.append(f"\\draw[-{{Latex[length=1.3mm]}},red!70!black] ({X(xx)},{top+hh:.3f}) -- ({X(xx)},{top:.3f});")
            out.append(f"\\node[red!70!black,above] at ({X(b if w1>w0 else a)},{top+hmax:.3f}) {{${fmt(wm)}$ {self.unit}/m}};")
        # point loads
        for x, P in self.pts:
            out.append(f"\\draw[-{{Latex[length=2.4mm]}},very thick,red!70!black] ({X(x)},1.55) -- ({X(x)},{top:.3f});")
            out.append(f"\\node[red!70!black,above] at ({X(x)},1.55) {{${fmt(P)}$ {self.unit}}};")
        # supports and reactions
        if self.kind == 'ss':
            for xs_, R, nm in ((self.xa, self.RA, 'A'), (self.xb, self.RB, 'B')):
                pass
            out.append(f"\\draw[thick,fill=gray!15] ({X(self.xa)},0) -- ++(-0.2,-0.32) -- ++(0.4,0) -- cycle;")
            out.append(f"\\draw[thick,fill=gray!15] ({X(self.xb)},0) -- ++(-0.2,-0.26) -- ++(0.4,0) -- cycle;")
            out.append(f"\\draw ({X(self.xb)},0) ++(-0.1,-0.31) circle (0.05) ++(0.2,0) circle (0.05);")
            ra_name = self.names.get(self.xa, 'A'); rb_name = self.names.get(self.xb, 'B')
            out.append(f"\\draw[-{{Latex[length=2.2mm]}},very thick,green!45!black] ({X(self.xa)},-1.25) -- ({X(self.xa)},-0.42);")
            out.append(f"\\node[green!35!black,below,align=center] at ({X(self.xa)},-1.25) {{$R_{{{ra_name}}}={fmt(self.RA)}$ {self.unit}}};")
            out.append(f"\\draw[-{{Latex[length=2.2mm]}},very thick,green!45!black] ({X(self.xb)},-1.25) -- ({X(self.xb)},-0.42);")
            out.append(f"\\node[green!35!black,below,align=center] at ({X(self.xb)},-1.25) {{$R_{{{rb_name}}}={fmt(self.RB)}$ {self.unit}}};")
        else:
            out.append(f"\\fill[pattern=north east lines] (-0.3,-0.7) rectangle (0,0.92);\\draw[thick] (0,-0.7) -- (0,0.92);")
            out.append(f"\\draw[-{{Latex[length=2.2mm]}},very thick,green!45!black] (0.25,-1.25) -- (0.25,-0.05);")
            out.append(f"\\node[green!35!black,below right] at (0.05,-1.25) {{$R_A={fmt(self.RA)}$ {self.unit},\\ \\ $M_A={fmt(abs(self.MA))}$ {self.munit} (hogging)}};")
        # point names (below the beam, right of the point; supports get them outside)
        for x in self.keyxs():
            nm = self.names.get(x)
            if not nm: continue
            if x == 0:
                out.append(f"\\node[left] at (-0.12,0.11) {{\\textbf{{{nm}}}}};")
            elif abs(x-L) < 1e-9:
                out.append(f"\\node[right] at ({X(x)}+0.12,0.11) {{\\textbf{{{nm}}}}};")
            else:
                out.append(f"\\node[below right=0pt and -2pt,font=\\footnotesize\\sffamily\\bfseries] at ({X(x)},0) {{{nm}}};")
                out.append(f"\\draw[gray] ({X(x)},0) -- ({X(x)},-0.08);")
        # dimension line
        ks = self.keyxs(); yd = -0.62
        for i in range(len(ks)-1):
            a, b = ks[i], ks[i+1]
            if b-a < 1e-9: continue
            out.append(f"\\draw[{{Latex[length=1.5mm]}}-{{Latex[length=1.5mm]}},thin] ({X(a)},{yd}) -- ({X(b)},{yd}) node[midway,fill=white,inner sep=1pt,font=\\scriptsize\\sffamily] {{{fmt(b-a)} m}};")
        for x in ks:
            out.append(f"\\draw[thin,gray] ({X(x)},{yd-0.12}) -- ({X(x)},{yd+0.12});")
        # ---------------- SFD
        e = 1e-7
        y0 = -3.4
        xs = []
        for x in ks:
            xs += [x-e, x+e]
        for xz in self.zero_shear(): xs.append(xz)
        n = 400
        xs += [L*i/n for i in range(n+1)]
        xs = sorted(x for x in set(xs) if 0 <= x <= L)
        vmax = max(abs(self.V(x)) for x in xs) or 1
        sv = self.sf_h/vmax
        pts = [(0, 0)] + [(x, self.V(x)) for x in xs if 0 < x < L] + [(L, 0)]
        poly = " -- ".join(f"({X(x)},{y0+v*sv:.3f})" for x, v in pts)
        out.append(f"\\node[left,font=\\sffamily\\bfseries\\small,mainc] at (-0.15,{y0}) {{SFD}};")
        out.append(f"\\begin{{scope}}\\clip (-0.1,{y0}) rectangle ({X(L)}+0.1,{y0+self.sf_h+0.3});\\fill[blue!15] {poly} -- cycle;\\end{{scope}}")
        out.append(f"\\begin{{scope}}\\clip (-0.1,{y0}) rectangle ({X(L)}+0.1,{y0-self.sf_h-0.3});\\fill[red!15] {poly} -- cycle;\\end{{scope}}")
        out.append(f"\\draw[thick,blue!50!black] {poly};")
        out.append(f"\\draw[thin] (0,{y0}) -- ({X(L)},{y0});")
        # labels at key points
        done = []
        for x in ks:
            for side, xx in (('L', x-e), ('R', x+e)):
                if xx < 0 or xx > L: continue
                v = self.V(xx)
                if abs(v) < 1e-9: continue
                key = (round(x, 6), round(v, 6))
                if key in done: continue
                done.append(key)
                anchor = 'above' if v > 0 else 'below'
                hx = 'left' if side == 'L' else 'right'
                if x == 0: hx = 'right'
                if x == L: hx = 'left'
                out.append(f"\\node[{anchor} {hx}=-1pt,font=\\scriptsize\\sffamily,blue!40!black] at ({X(x)},{y0+v*sv:.3f}) {{${fmt(v)}$}};")
        for xz in self.zero_shear():
            out.append(f"\\draw[dashed,gray] ({X(xz)},{y0+0.25}) -- ({X(xz)},{y0-3.0});")
            out.append(f"\\node[font=\\scriptsize\\sffamily,fill=white,inner sep=1pt] at ({X(xz)},{y0+0.38}) {{$x={fmt(xz,3)}$ m}};")
        out.append(f"\\node[right,font=\\scriptsize\\sffamily,gray] at ({X(L)},{y0}) {{{self.unit}}};")
        # ---------------- BMD
        y1 = y0-3.5
        Ms = [(x, self.M(x)) for x in xs]
        mmax = max(abs(m) for x, m in Ms) or 1
        sm = self.bm_h/mmax
        poly = " -- ".join(f"({X(x)},{y1+m*sm:.3f})" for x, m in [(0, 0)] + Ms + [(L, 0)])
        out.append(f"\\node[left,font=\\sffamily\\bfseries\\small,mainc] at (-0.15,{y1}) {{BMD}};")
        out.append(f"\\fill[orange!18] {poly} -- cycle;")
        out.append(f"\\draw[thick,orange!60!black] {poly};")
        out.append(f"\\draw[thin] (0,{y1}) -- ({X(L)},{y1});")
        for x in ks:
            m = self.M(x)
            if abs(m) < 1e-9: continue
            anchor = 'above' if m > 0 else 'below'
            out.append(f"\\fill[orange!60!black] ({X(x)},{y1+m*sm:.3f}) circle (1.2pt);")
            out.append(f"\\node[{anchor},font=\\scriptsize\\sffamily,orange!40!black] at ({X(x)},{y1+m*sm:.3f}) {{${fmt(m)}$}};")
        for xz in self.zero_shear():
            m = self.M(xz)
            out.append(f"\\fill[red!70!black] ({X(xz)},{y1+m*sm:.3f}) circle (1.6pt);")
            yy = y1+m*sm; yl = yy+(0.55 if m > 0 else -0.55)
            out.append(f"\\draw[red!60!black,thin] ({X(xz)},{yy:.3f}) -- ({X(xz)},{yl:.3f});")
            out.append(f"\\node[{'above' if m>0 else 'below'}=0pt,font=\\scriptsize\\sffamily\\bfseries,red!60!black,fill=white,inner sep=1pt] at ({X(xz)},{yl:.3f}) {{max ${fmt(m)}$}};")
        out.append(f"\\node[right,font=\\scriptsize\\sffamily,gray] at ({X(L)},{y1}) {{{self.munit}}};")
        out.append("\\end{tikzpicture}")
        return "\n".join(out)

    def write(self):
        with open(os.path.join(OUT, f"beam_{self.name}.tex"), 'w') as f:
            f.write("% generated by gen_beams.py\n" + self.tikz() + "\n")
        self.report()


BEAMS = [
    # Past papers
    Beam('midfeb24', 6, pts=[(1, 4), (2, 4)], udl=[(1, 2, 2)], uvl=[(3, 6, 0, 2)],
         names={0: 'A', 1: 'C', 2: 'D', 3: 'E', 6: 'B'}),
    Beam('midfeb25', 7, pts=[(5, 5)], udl=[(0, 4, 2)], names={0: 'A', 4: 'C', 5: 'D', 7: 'B'}),
    Beam('midfeb26', 6, pts=[(1, 5), (5, 10)], udl=[(2, 4, 2)],
         names={0: 'A', 1: 'C', 2: 'D', 4: 'E', 5: 'F', 6: 'B'}),
    Beam('midfeb26cant', 4, kind='cant', pts=[(4, 20)], udl=[(0, 4, 5)], names={0: 'A', 4: 'B'}),
    Beam('endmay24', 4.5, pts=[(3.5, 12)], udl=[(2.5, 4.5, 10)], names={0: 'A', 2.5: 'B', 3.5: 'C', 4.5: 'D'}),
    Beam('enddec24', 7, pts=[(3, 3), (5, 5)], udl=[(0, 3, 2), (3, 5, 1)], names={0: 'A', 3: 'C', 5: 'D', 7: 'B'}),
    Beam('endmay25', 10, pts=[(2, 1), (5, 5), (6, 4), (8, 3)], udl=[(0, 5, 1.2), (6, 10, 2)],
         names={0: 'A', 2: 'C', 5: 'D', 6: 'E', 8: 'F', 10: 'B'}),
    Beam('enddec25', 10, pts=[(2, 50), (6, 40)], udl=[(2, 6, 10)], names={0: 'A', 2: 'C', 6: 'D', 10: 'B'}),
    Beam('enddec23', 10, pts=[(8, 10)], udl=[(0, 4, 20)], names={0: 'A', 4: 'C', 8: 'D', 10: 'B'}),
    # Practice twins (new numbers)
    Beam('pr_ss1', 8, pts=[(6, 6)], udl=[(0, 4, 3)], names={0: 'A', 4: 'C', 6: 'D', 8: 'B'}),
    Beam('pr_ss2', 6, pts=[(1.5, 4), (5, 8)], udl=[(2, 5, 2)], names={0: 'A', 1.5: 'C', 2: 'D', 5: 'E', 6: 'B'}),
    Beam('pr_cant', 3, kind='cant', pts=[(3, 10), (1.5, 6)], udl=[(0, 3, 4)], names={0: 'A', 1.5: 'C', 3: 'B'}),
    Beam('pr_ss3', 10, pts=[(2, 2), (4, 6), (7, 3)], udl=[(0, 4, 1), (6, 10, 1.5)],
         names={0: 'A', 2: 'C', 4: 'D', 6: 'E', 7: 'F', 10: 'B'}),
    Beam('pr_uvl', 6, pts=[(1, 5)], uvl=[(3, 6, 0, 3)], names={0: 'A', 1: 'C', 3: 'D', 6: 'B'}),
    # concept-book examples
    Beam('ex_central', 4, pts=[(2, 10)], names={0: 'A', 2: 'C', 4: 'B'}),
    Beam('ex_udl', 4, udl=[(0, 4, 5)], names={0: 'A', 4: 'B'}),
    Beam('ex_cant_point', 3, kind='cant', pts=[(3, 10)], names={0: 'A', 3: 'B'}),
    Beam('ex_cant_udl', 3, kind='cant', udl=[(0, 3, 4)], names={0: 'A', 3: 'B'}),
    Beam('ex_purebend', 6, pts=[(1.5, 10), (4.5, 10)], names={0: 'A', 1.5: 'C', 4.5: 'D', 6: 'B'}),
]

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for b in BEAMS:
        b.write()
