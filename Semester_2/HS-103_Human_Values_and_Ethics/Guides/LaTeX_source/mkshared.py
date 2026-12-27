# builds end_u12.tex and other %%SHARED markers from the mid-sem sources (so that both books stay the same)
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=''.join(open(f).read()+'\n' for f in ['mid_u1a.tex','mid_u2a.tex','mid_u2b.tex','mid_u1b.tex'])
def block(lab):
    i=src.index('\\label{sol:%s}'%lab); s=src.rindex('\\begin{qbox}',0,i)
    e=min(x for x in [src.find('\n% ---',i),src.find('\\begin{qbox}',i),src.find('\n% ===',i),src.find('\n\\figblock',i),src.find('\n\\subsection',i)] if x>0)
    return src[s:e].rstrip()+'\n'
t=open('end_u12.tex').read()
_b=block
block=lambda l:_b(l).replace('Never in a mid-sem; End May 2024','End May 2024')
t=re.sub(r'%%SHARED (\w+)',lambda m:block(m[1]),t)
open('end_u12_built.tex','w').write(t)
