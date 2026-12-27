# builds c/*.tex (concept text shared from the Concepts Book, worked examples removed)
import re
def secs(f):
    s=open(f).read(); parts=re.split(r'(?m)^(?=\\section\{)',s)[1:]; d={}
    for p in parts:
        t=re.match(r'\\section\{(.*)\}(\\label\{.*\})?\n',p); d[t[1].split('}')[0]]=p[t.end():]
    return d
D={}
for f in('cb1_dc','cb2_ac','cb3_threephase','cb4_magnetic','cb5_transformer','cb6_machines','cb7_instruments'): D.update(secs(f+'.tex'))
def put(n,key,drop=(),ex=True):
    k=[x for x in D if x.startswith(key)]; assert len(k)==1,(key,k); s=D[k[0]]
    if ex: s=re.sub(r'\\begin\{exbox\}.*?\\end\{exbox\}\n?','',s,flags=re.S)
    s=re.sub(r'\\unitbanner.*\n','',s)
    s=re.sub(r'(?m)^\\asks\{.*\}\n?','',s)
    for d in drop:
        assert re.search(d,s,re.S),(n,d); s=re.sub(d,'',s,flags=re.S)
    s=s.replace(r'\subsection',r'\subsubsection'); assert r'\ref' not in s,n
    open('c/%s.tex'%n,'w').write(s)
fm=lambda t:r'\\begin\{fullmarks\}\{'+t+r'.*?\\end\{fullmarks\}\n?'
put('kirch','Kirchhoff'); put('div','Series and parallel;'); put('sd','Star--delta'); put('st','Source transf')
put('nodal','Nodal'); put('mesh','Mesh'); put('sup','Superp'); put('thev','Thevenin'); put('mp','Maximum power'); put('trans','Switching')
put('acgen','How AC'); put('wave','Average, rms'); put('phasor','Phasors'); put('rlc','R, L and C in'); put('series','Series AC',[r'\\textbf\{Choke.*?\n'])
put('par','Parallel and series'); put('pf','Power factor and'); put('res','Resonance in a series'); put('pres','Resonance in a parallel')
put('three','Why three'); put('yd','Star and delta',); put('mag','Magnetic q'); put('gap','Magnetic circuits'); put('bh','B--H')
put('ind','Induced EMF'); put('exc','DC and AC'); put('tr','The transformer: pr'); put('treq','Equivalent'); put('trph','Phasor diagrams'); put('test','Open-c'); put('eff','Efficiency')
put('dc','The DC machine'); put('acm','AC machines'); put('instr','Classification'); put('pmmc','PMMC'); put('mi','Moving'); put('range','Ammeter'); put('watt','Wattmeter')
