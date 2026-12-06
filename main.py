import json,re,os
W=lambda s:re.findall('\w+',s)
L=lambda s:[w.lower()for w in W(s)]
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
for f in os.listdir('/input'):
 if f[-3:]=='.in':
  c=json.load(open('/input/'+f,'rb'))
  m=c['message'];H=c['history']
  M={w for w in L(m)if len(w)>2}
  R=[]
  for h in H:
   if h[:6]=='user: 'and any(len(w)>2 and w in M for w in L(h[6:])):
    R+=N(h[6:])
  S="hp yay sd hug tr nap ax safe ag vent ec hype ln alone br game".split()
  r=c['name']+', '+S[S.index(c['mood'][0]+c['mood'][2])+1]+' '+' '.join(R)+'!'
  p=[h[11:]for h in H if h[:11]=='companion: ']
  if p and L(r)==L(p[-1]):r+=' too'
  E=[]
  for n in N(m):
   if E and len(E[-1])+len(n)<100:E[-1]+=' '+n
   else:E+=n,
  open('/output/'+f[:-3]+'.out','w').write(json.dumps({"reply":r,"remember":E})+'\n')
