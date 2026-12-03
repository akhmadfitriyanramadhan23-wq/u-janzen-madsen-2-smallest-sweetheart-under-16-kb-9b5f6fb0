import glob,json,re
F=lambda s:re.findall(r'\w+',s)
L=lambda s:[w.lower() for w in F(s)]
N=lambda w:w[0].isupper()
p=glob.glob('/input/*.in')[0]
n,m,h,s=json.load(open(p)).values()
mw={w for w in L(s)if w[2:]}
U=[x[6:]for x in h if x[0]=='u']
B=[x for x in U if{*L(x)}&mw]
R=[w for x in B for w in F(x)if N(w)]
w={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}[m]
r=f"Oh {n}, {w}! I remember {' '.join(R)or'you'}."
c=next((x[11:]for x in h[::-1]if x[0]=='c'),0)
if c and L(r)==L(c):r+=' Again.'
e=list(dict.fromkeys(w for w in F(s)if N(w)))
json.dump({'reply':r,'remember':e},open('/output/'+p[6:-3]+'.out','w'))
