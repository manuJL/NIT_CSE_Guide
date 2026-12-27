"""Split topics/q_*.tex into qmid/ and qend/ (by the exam tag of every solved box) and add labels q:<topic><n>."""
import re,glob,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
for d in('qmid','qend','qall'): os.makedirs(d,exist_ok=True)
tot=dict(qmid=0,qend=0,qall=0)
for f in sorted(glob.glob('topics/q_*.tex')):
    t=os.path.basename(f)[2:-4]; s=open(f).read()
    parts=re.split(r'(\\begin\{pyq\}.*?\\end\{pyq\})',s,flags=re.S)
    head=parts[0].rstrip()+'\n'; out=dict(qmid=[],qend=[],qall=[]); n=0
    for p in parts[1:]:
        if not p.startswith(r'\begin{pyq}'):
            if p.strip() and not re.fullmatch(r'(\s|%[^\n]*)*',p): print('LOOSE',f,repr(p[:80]))
            continue
        n+=1; first=p.split('\n')[0]; tag=first[first.rindex('}{')+2:-1]
        q=p.replace(r'\begin{pyq}',r'\begin{pyq}[label={q:%s%d}]'%(t,n),1)
        out['qall'].append(q)
        if 'Mid' in tag: out['qmid'].append(q)
        if 'End' in tag: out['qend'].append(q)
        print(f'{t}{n:<3}',first[11:].split('}{')[0][:60],'|',tag)
    for k,v in out.items():
        tot[k]+=len(v); open(f'{k}/{t}.tex','w').write((head+'\n\n'.join(v)+'\n') if v else '% none\n')
print(tot)
