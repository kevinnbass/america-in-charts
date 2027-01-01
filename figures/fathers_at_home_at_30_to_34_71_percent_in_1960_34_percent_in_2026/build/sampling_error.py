"""standard errors of 2026 from the 160 replicate weights"""
import zipfile,csv,io
z=zipfile.ZipFile('asecpub26csv.zip')
def rd(p): n=[x for x in z.namelist() if x.lower().split('/')[-1].startswith(p)][0]; r=csv.reader(io.TextIOWrapper(z.open(n),'latin-1')); return next(r),r
h,r=rd('pppub'); c=[h.index(x) for x in 'PH_SEQ PPPOS A_LINENO A_AGE A_SEX A_MARITL PEPAR1 PEPAR2'.split()]; M={};K=set()
for x in r:
    v=[int(float(x[j])) for j in c]
    if v[3]<18 and v[5]==7: K|={(v[0],n) for n in v[6:8] if n>0}
    if v[4]==1 and 30<=v[3]<=44: M[v[0],v[1]]=v
h,r=rd('asec_csv_repwgt'); u=[q.upper() for q in h]; a,b=u.index('H_SEQ'),u.index('PPPOS'); W=sorted((j for j,q in enumerate(u) if q.startswith('PWWGT')),key=lambda j:int(u[j][5:])); T={g:([0]*161,[0]*161) for g in (30,35,40)}
for x in r:
    k=(int(float(x[a])),int(float(x[b])))
    if k in M:
        v=M[k]; t,s=T[v[3]//5*5]; own=(v[0],v[2]) in K
        for i,j in enumerate(W):
            w=float(x[j]); t[i]+=w; s[i]+=w*own
for g,(t,s) in T.items(): e=[100*p/q for p,q in zip(s,t)]; print('2026 men',g,g+4,'%.2f se %.2f'%(e[0],(4/160*sum((x-e[0])**2 for x in e[1:]))**.5))
