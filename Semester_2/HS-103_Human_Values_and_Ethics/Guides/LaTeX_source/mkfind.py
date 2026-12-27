# page finder for the Concepts Book: reads page numbers from the .aux files of the two guides
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def L(f): return dict(re.findall(r'\\newlabel\{sol:(\w+)\}\{\{[^}]*\}\{(\d+)\}',open(f).read()))
m,e=L('HS103_MidSem_Guide.aux'),L('HS103_EndSem_Guide.aux')
import sys
mt=open('mid_u1a.tex').read()+open('mid_u1b.tex').read()+open('mid_u2a.tex').read()+open('mid_u2b.tex').read()
def find(t):
    i=mt.index('{Q · '+t); return re.search(r'\\label\{sol:(\w+)\}',mt[i:])[1]
R=[("Values, morals, ethics",["Values, morals","Can an action","Promotion"],[]),
("Personal and professional ethics",["Personal vs","Friend approves"],["E39"]),
("Determinants of ethics",[],["E35"]),("Dimensions of ethics",[],["E37"]),
("Indian and Western ethics",["Indian vs"],[]),("Private and public",["Private vs"],["M8"]),
("Human values, trust",["Define value","Belief vs","Trust and"],["E38"]),
("Reformers and learning theory",["Role of great","Bandura","Widespread"],["E36"]),
("Family, society, education",["Family, society","Two siblings"],[]),
("Normative theories, utilitarianism, Kant",["Explain the normative","Hospital","Ferry"],["E26"]),
("Psychological egoism",["Psychological egoism"],["E34","M12"]),
("Social contract",["The company that"],["E31","E32"]),
("Stakeholder and stockholder",["Stakeholder"],["E33"]),
("Trusteeship",["Gandhi's","Trusteeship: a"],["E31","E32"]),
("Forsyth",["Forsyth"],["Xforsyth"]),("Kohlberg",["Kohlberg's","Person A","Tax"],[]),("Piaget",["Piaget"],[]),
("Industry-wide code",["Need for an"],[]),("Responsible engineers",["Features of","Sarah and","Skills"],["E39"]),
("Emotional intelligence",[],["E1","E2","E4","E6"]),("Mindfulness",[],["Xmind"]),("CSR",[],["E9","E10","E11"]),
("Consumer protection",[],["E12","E13","E14"]),("Environmental ethics",[],["E15","E16"]),("Industry, policies, ISO 14000",[],["Xiso"]),
("Behavioural issues at work",[],["E8","Xsurv"]),("Human relations",[],["E7"]),("Attitude and dissonance",[],["E17","E18","E19","E20"]),
("Attribution",[],["E21","E22","E23"]),("Persuasion",[],["Xpers"]),("Virtue and common good",[],["E25","E27"]),
("Seven values",[],["Xpillars"]),("Fundamental Duties",[],["E28","E29"]),("Rights; Directive Principles",[],["E30","Xdpsp"])]
o=''
for t,a,b in R:
    A=', '.join(sorted({m[find(x)] for x in a},key=int)) or '--'; B=', '.join(sorted({e[x] for x in b},key=int)) or '--'
    o+=f'{t} & {A} & {B}\\\\\n'
open('con_find.tex','w').write(r'''\begin{center}{\small\begin{tabularx}{\linewidth}{@{}LP{4.2cm}P{4.2cm}@{}}\toprule
\textbf{Topic} & \textbf{Mid-Sem Guide, page} & \textbf{End-Sem Guide, page}\\\midrule
'''+o+r'''\bottomrule\end{tabularx}}\end{center}
'''); print(o)
