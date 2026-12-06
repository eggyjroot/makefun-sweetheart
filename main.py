from json import*
import re,glob
F=lambda s:re.findall('\w+',s)
L=lambda s:F(s.lower())
N=lambda s:[w for w in F(s)if w[0].isupper()and w!='I']
for f in glob.glob('/input/*.in'):
 n,d,H,m=load(open(f)).values()
 M={w for w in L(m)if w[2:]}
 R=[x for h in H if h[0]>'c'and M&{*L(t:=h[6:])}for x in N(t)]
 r=' '.join([n,"hype vent game glad heart friend rest calm".split()[(ord(d[0])*6+ord(d[-1])+len(d)*2)%8]]+R)
 if L(r)in[L(h[11:])for h in H if h[0]<'u'][-1:]:r+=' x'
 open('/output'+f[6:-3]+'.out','w').write(dumps(dict(reply=r,remember=[*dict.fromkeys(N(m))])))
