# splits a bank file (blocks "%% id") into q/<id>.tex
import re,sys
for f in sys.argv[1:]:
    for b in re.split(r'(?m)^%% ',open(f).read())[1:]:
        n,t=b.split('\n',1); t=re.sub(r'(\\\]|\\end\{align\*\})\s*\\mk\{',r'\1\\mkd{',t); open('q/%s.tex'%n.strip(),'w').write(t)

T=dict((l.split('|')[0],l.strip().split('|')[1:]) for l in open('traps.txt'))
import glob
for f in glob.glob('q/*.tex'):
    k=f[2:-4]; s=open(f).read()
    if '\\traps{' not in s:
        if k in T:
            i=s.rindex('\\end{qbox}'); s=s[:i]+'\\traps{%s & %s}\n'%tuple(T[k])+s[i:]; open(f,'w').write(s)
        else: print('no traps',k)
