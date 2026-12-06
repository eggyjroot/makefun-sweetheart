from json import*
import re,glob
i=lambda w:re.findall('\w+',w.lower());h=lambda w:[w for w in re.findall('\w+',w)if w[0].isupper() and w!='I']
for a in glob.glob('/input/*.in'):
 n,b,d,e=load(open(a)).values();y={w for w in i(e)if w[2:]}
 T=[w for x in d if x[0]=='u'and y&{*i(c:=x[6:])}for w in h(c)]
 s=' '.join([n,'vent safe friend glad rest hype quest hug'.split()[(3*ord(b[0])+ord(b[-2])-len(b))&7]]+T)
 if i(s)in[i(x[11:])for x in d if x[0]=='c'][-1:]:s+=' i'
 open('/output'+a[6:-3]+'.out','w').write(dumps(dict(reply=s,remember=[*dict.fromkeys(h(e))])) )