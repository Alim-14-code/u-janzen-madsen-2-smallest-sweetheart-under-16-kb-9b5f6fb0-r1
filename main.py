import json,re,glob as g
w=re.compile(r'\w+').findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
N=lambda x:x[0].isupper()and x!='I'
for f in g.glob('/input/*.in'):
 d=json.load(open(f,'rb'));u=w(d['message']);s={x.lower()for x in u if len(x)>2}
 q=[*dict.fromkeys(x for h in d['history']if h[4]==':'for t in[w(h[6:])]if{x.lower()for x in t if len(x)>2}&s for x in t if N(x))]
 e=[*dict.fromkeys(x for x in u if N(x))]
 json.dump({'reply':f"{d['name']}, {M[d['mood']]} {' '.join(q)} i am here with you always",'remember':e},open('/output/'+f[7:-3]+'.out','w'))