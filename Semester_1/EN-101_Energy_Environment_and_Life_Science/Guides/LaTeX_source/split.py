# cut bulk/*.tex into q/<code>.tex at lines '%%CODE'; write marks as "2 marks"
import re,glob
def w(m):
    x=m[1]; 
    if not re.fullmatch(r'[\d.]+',x): return r'\mk{2 marks for the end-sem form}'
    return r'\mk{%s}'%({'0.5':'½ mark','1':'1 mark'}.get(x) or x.replace('.5','½')+' marks')
n=0
for f in sorted(glob.glob('bulk/*.tex')):
    for m in re.finditer(r'(?ms)^%%(\w+)\n(.*?)(?=^%%\w+\n|\Z)',open(f).read()):
        s=re.sub(r'\\mk\{([^}]*)\}',w,m[2])
        s=re.sub(r'\\st\{([^\n]*?)\}\{(\\mk\{[^}]*\}) ?',r'\\st{\1 \2}{',s)
        open(f'q/{m[1]}.tex','w').write(s); n+=1
print(n)
