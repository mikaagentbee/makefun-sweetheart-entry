import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I' and w[0].isupper()
g=os.environ.get
i=g('MAKEFUN_INPUT_DIR','/input')
o=g('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(i)if x.endswith('.in')][0]
c=json.load(open(i+'/'+f,encoding='utf-8'))
m={w.lower()for w in W(c['message'])if len(w)>2}
U=[h[6:]for h in c['history']if h[:6]=='user: ']
L=[h[11:]for h in c['history']if h[:11]=='companion: ']
R=[]
for l in U:
 if any(len(w)>2 and w.lower()in m for w in W(l)):R+=[w for w in W(l)if N(w)and w not in R]
T=[]
for w in W(c['message']):
 if N(w)and w not in T:T+=[w]
r=f"oh {c['name']}, {M.get(c['mood'],'love')}!"
if R:r+=' i remember '+' '.join(R)+'.'
if L:
 p=[w.lower()for w in W(L[-1])]
 while[w.lower()for w in W(r)]==p:r+=' again'
e=[]
for n in T:
 if e and len(e[-1])+1+len(n)<101:e[-1]+=' '+n
 else:e+=[n]
open(o+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
