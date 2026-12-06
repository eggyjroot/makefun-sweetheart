import json,re,os
W=re.compile('\w+').findall
L=lambda s:[w.lower()for w in W(s)]
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
I,O=[os.getenv('MAKEFUN_%s_DIR'%x,'/'+x.lower())for x in('INPUT','OUTPUT')]
for f in os.listdir(I):
 if f[-3:]=='.in':
  n,mo,H,m=json.load(open(I+'/'+f,'rb')).values()
  M={w for w in L(m)if len(w)>2}
  R=[x for h in H if h[0]=='u'for t in[h[6:]]if M&set(L(t))for x in N(t)]
  S="hp yay sd hug tr nap ax safe ag vent ec hype ln alone br game".split()
  r=' '.join([n+',',S[S.index(mo[0]+mo[2])+1]]+R)+'!'
  if L(r)in[L(h[11:])for h in H if h[0]=='c'][-1:]:r+=' too'
  E=[]
  for x in N(m):E=E[:-1]+[E[-1]+' '+x]if E and len(E[-1]+x)<100 else E+[x]
  open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':E}))
