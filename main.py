import json,re,os
W=re.compile('\w+').findall
L=lambda s:[w.lower()for w in W(s)]
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
I=os.getenv('MAKEFUN_INPUT_DIR','/input');O=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f[-3:]=='.in':
  n,mo,H,m=json.load(open(I+'/'+f,'rb')).values()
  M={w for w in L(m)if len(w)>2}
  R=[x for h in H if h[0]=='u'for t in[h[6:]]if any(w in M for w in L(t)if len(w)>2)for x in N(t)]
  S="hp yay sd hug tr nap ax safe ag vent ec hype ln alone br game".split()
  r=' '.join([n+',',S[S.index(mo[0]+mo[2])+1]]+R)+'!'
  p=[h[11:]for h in H if h[0]=='c']
  if p and L(r)==L(p[-1]):r+=' too'
  E=[]
  for x in N(m):
   if E and len(E[-1]+x)<100:E[-1]+=' '+x
   else:E+=x,
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':E})+'\n')
