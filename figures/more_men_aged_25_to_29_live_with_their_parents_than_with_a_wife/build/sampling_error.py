"""python3 -I sampling_error.py ZIP YEAR : men and women 25-29 and 25-34 with replicate-weight standard errors (160 replicates, variance = 4/160 * sum of squares). Prints the rows of sources/sampling_error.tsv: year, group, what, percent, standard error"""
import sys,zipfile,csv,io
z=zipfile.ZipFile(sys.argv[1]); y=sys.argv[2]
def rd(p): 
    n=[x for x in z.namelist() if x.lower().split('/')[-1].startswith(p)][0]; r=csv.reader(io.TextIOWrapper(z.open(n),'latin-1')); return next(r),r
h,r=rd('pppub'); C='PH_SEQ PPPOS A_AGE A_SEX A_EXPRRP A_MARITL PECOHAB PEMLR A_HSCOL MARSUPWT PRWKSTAT A_ENRLW'.split(); i=[h.index(c) for c in C]; ln,sl=h.index('A_LINENO'),h.index('A_SPOUSE')
K={}; X={}; L={}
for x in r:
    v=[int(float(x[j])) for j in i]; X[v[0],int(x[ln])]=v[3]
    if 25<=v[2]<=34: K[v[0],v[1]]=v; L[v[0],v[1]]=int(x[sl])
for k,v in K.items(): v.append(X.get((v[0],L[k]),0) if v[5] in(1,2) else 0)      # the sex of the spouse in the home: 1 a husband, 2 a wife
h,r=rd('asec_csv_repwgt'); u=[c.upper() for c in h]; a,b=u.index('H_SEQ'),u.index('PPPOS'); W0=[j for j,c in enumerate(u) if c.startswith('PWWGT')]; W0.sort(key=lambda j:int(u[j][5:])); assert len(W0)==161
R=[]
for x in r:
    k=(int(float(x[a])),int(float(x[b])))
    if k in K: R.append((K[k],[float(x[j]) for j in W0]))
assert len(R)==len(K)
home=lambda v:v[4]==5 and v[5] not in(1,2); homeA=lambda v:v[4]==5; sp=lambda v:v[5] in(1,2); coh=lambda v:v[6]>0 and not sp(v); emp=lambda v:v[7] in(1,2); sch=lambda v:v[8] in(1,2); wife=lambda v:v[12]==2; out=lambda v:v[11]==2
def T(f,b):
    t=[0.0]*161
    for v,w in R:
        if b(v) and f(v): 
            for j in range(161): t[j]+=w[j]
    return t
def est(n,q,m=None):
    e=[100*n[j]/q[j]-(100*m[j]/q[j] if m else 0) for j in range(161)]; return e[0],(4/160*sum((x-e[0])**2 for x in e[1:]))**.5
one=lambda v:True
for nm,b in (('men 25-29',lambda v:v[3]==1 and v[2]<30),('women 25-29',lambda v:v[3]==2 and v[2]<30),('men 25-34',lambda v:v[3]==1),('women 25-34',lambda v:v[3]==2),('all 25-34',one)):
    q=T(one,b); H=T(home,b); A=T(homeA,b); S=T(sp,b); N=T(lambda v:not sp(v),b)
    p=lambda s,t:print(y,nm,s,f'{t[0]:.2f}',f'{t[1]:.2f}',sep='\t')
    p('child of householder',est(A,q)); p('child of householder, no spouse',est(H,q)); p('spouse',est(S,q)); p('gap parents minus spouse',est(H,q,S)); p('unmarried partner',est(T(coh,b),q))
    p('at home and partner, no spouse',est(T(lambda v:home(v) and coh(v),b),q))
    p('of those without spouse: at home',est(H,N)); hb=lambda v:b(v) and homeA(v); hq=T(one,hb); p('of those at home: employed',est(T(emp,hb),hq)); p('of those at home: in school',est(T(sch,hb),hq))
    if nm[:3]=='men': F=T(wife,b); p('wife',est(F,q)); p('gap parents minus wife',est(H,q,F))
    o=lambda v:b(v) and out(v); oq,oh,os=T(one,o),T(home,o),T(sp,o); p('of those out of school: child of householder, no spouse',est(oh,oq)); p('of those out of school: spouse',est(os,oq)); p('of those out of school: gap parents minus spouse',est(oh,oq,os))
    p('of those at home: full-time schedule',est(T(lambda v:v[10] in(2,3,4,5),hb),hq))
