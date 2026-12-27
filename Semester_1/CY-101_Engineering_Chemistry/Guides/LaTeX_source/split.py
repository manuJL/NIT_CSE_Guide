"""split.py FILE...: raw/*.txt with '@@KEY' lines -> q/KEY.tex"""
import re,sys,glob,os
H=os.path.dirname(os.path.abspath(__file__))
seen=set()
for f in sorted(glob.glob(H+'/raw/*.txt')):
    for p in re.split(r'^@@',open(f).read(),flags=re.M)[1:]:
        k,b=p.split('\n',1); k=k.strip(); assert k not in seen,k; seen.add(k)
        open(f'{H}/q/{k}.tex','w').write('\\begin{pyq}{'+k+'}\n'+b.strip()+'\n\\end{pyq}\n')
sys.path.insert(0,H)
import qdb
print(len(seen),'done; missing:',[k for k in qdb.K if k not in seen],'unknown:',[k for k in seen if k not in qdb.K])
