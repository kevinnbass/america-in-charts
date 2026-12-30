"""python3 -I larger_survey.py csv_pus.zip : counts the ACS person file. Men and women 25-29 and 25-34: child of the householder (RELSHIPP 25-27, no spouse in the home), spouse present (MSP 1), 80 replicate weights (variance 4/80)"""
import sys,zipfile,csv,io,collections
z=zipfile.ZipFile(sys.argv[1]); D=collections.defaultdict(lambda:[0.0]*81); N=collections.Counter()
for n in z.namelist():
    if not n.lower().endswith('.csv'): continue
    f=io.TextIOWrapper(z.open(n),'latin-1'); h=next(f).rstrip('\n').split(','); REL='RELSHIPP' if 'RELSHIPP' in h else 'RELP'; a,s,r,m,e,sc=[h.index(c) for c in('AGEP','SEX',REL,'MSP','ESR','SCH')]; w=[h.index('PWGTP')]+[h.index(f'PWGTP{i}') for i in range(1,81)]
    for l in f:
        x=l.rstrip('\n').split(',')
        if not x[a].isdigit() or not 25<=int(x[a])<=34: continue
        g='25-29' if int(x[a])<30 else '30-34'; R=int(x[r]); c=R in((25,26,27) if REL=='RELSHIPP' else (2,3,4)); sp=x[m]=='1'; W=[int(x[i]) for i in w]
        ks=['all']+(['hh'] if R<(37 if REL=='RELSHIPP' else 16) else [])+(['child'] if c else [])+(['child_nospouse'] if c and not sp else [])+(['spouse'] if sp else [])+(['child_emp'] if c and x[e] in('1','2','4','5') else [])
        for k in ks:
            t=D[x[s],g,k]; N[x[s],g,k]+=1
            for j in range(81): t[j]+=W[j]
def E(n,q,o=None):
    v=[100*(n[j]-(o[j] if o else 0))/q[j] for j in range(81)]; return f'{v[0]:.2f} (se {(4/80*sum((x-v[0])**2 for x in v[1:]))**.5:.2f})'
add=lambda a,b:[p+q for p,q in zip(a,b)]
for s,nm in(('1','men'),('2','women')):
    for g in('25-29','25-34'):
        G=lambda k:D[s,g,k] if g=='25-29' else add(D[s,'25-29',k],D[s,'30-34',k])
        for q in('all','hh'): print(nm,g,'of',q,'| child',E(G('child'),G(q)),'| child no spouse',E(G('child_nospouse'),G(q)),'| spouse',E(G('spouse'),G(q)),'| gap',E(G('child_nospouse'),G(q),G('spouse')),'| n',N[s,'25-29','all'])
        print('   at home employed',E(G('child_emp'),G('child')))
