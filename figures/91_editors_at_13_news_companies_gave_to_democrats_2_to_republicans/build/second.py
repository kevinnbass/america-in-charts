"""The second way, written apart from pick.py and tally.py: other road into the files (by employer), other key for a person, other rule for the party."""
import csv,sys,re,glob,zipfile,collections
W,FEC=sys.argv[1:3]; csv.field_size_limit(10**9)
pty={}; cand={}
for z in sorted(glob.glob(FEC+'/cn*.zip')):
    if z[-6:-4]>'79': continue
    for l in zipfile.ZipFile(z).read('cn.txt').decode('latin-1').splitlines(): q=l.split('|'); cand[q[0]]=q[2]
for z in sorted(glob.glob(FEC+'/cm*.zip')):
    if z[-6:-4]>'79': continue
    for l in zipfile.ZipFile(z).read('cm.txt').decode('latin-1').splitlines(): q=l.split('|'); pty[q[0]]=cand.get(q[14]) or q[10]
WHAT={'nyt':r'NEW YORK TIMES|N\.?Y\.? TIMES|NYTIMES|^NYT\b','wapo':'WASHINGTON POST|WASH POST','fox':r'FOX NEWS|FOXNEWS|FOX BUSINESS|^FNC$','npr':r'NATIONAL PUBLIC RADIO|\bNPR\b','bloomberg':'BLOOMBERG','cnn':r'\bCNN|CABLE NEWS NETWORK','wsj':r'WALL STREET JOURNAL|DOW JONES|^WSJ','latimes':r'LOS ANGELES TIMES|\bL\.?A\.? TIMES','ap':r'ASSOCIATED PRESS|^AP$','usat':'USA TODAY|GANNETT','reuters':'REUTERS','nbc':r'NBC','abc':r'\bABC','cbs':r'\bCBS'}
def rows():
    for k in WHAT:
        for r in csv.reader(open(f'{W}/second/{k}.tsv',newline=''),delimiter='\t'): yield k,r[0],r[1],r[2],r[4],r[5],r[7],r[8],r[9],r[10],r[11],r[12]
    for y in range(2004,2013,2):
        for l in open(f'{W}/lake/old_{y}.psv',encoding='latin-1'):
            p=l.split('|')
            for k,x in WHAT.items():
                if re.search(x,p[11].upper()): yield k,str(y),p[0],p[5],p[7],p[9],p[11],p[12],p[14],p[15],p[18],p[19]; break
S=collections.defaultdict(lambda:[0,0])
for k,y,c,tp,name,st,emp,occ,amt,oth,memo,mt in rows():
    e=emp.upper();o=occ.upper()
    if not re.search(WHAT[k],e): continue
    if re.search(r'SELF|FREELANCE|RETIRED|STUDIO|ENTERTAIN|SPORTS|HATE|HEALTHCARE|BLOG|TURNER BR',e) or re.search(r'COURT|RETIRED|FORMER|ATTORNEY|LEGAL|MEDICAL|TECHNICAL EDITOR|FILM|MUSIC|GAME|SALES|MARKET|EVENT|ADVERT|SPORTS PROD',o): continue
    if k in('nbc','abc','cbs') and not re.search(r'NEWS|MSNBC|CNBC|RADIO|60 MIN|TODAY',e) and not re.search('NEWS|JOURNAL|REPORT|CORRESP',o) and not re.search(r'\b[KW][A-Z]{2,3}\b',e.replace('WALT','').replace('WILL','').replace('WITH','')): continue
    if k=='reuters' and 'THO' in e and not re.search('JOURNAL|REPORT|CORRESP',o): continue
    j='reporter' if re.search(r'REPORT|JOURNALIS|CORRESPOND|JOUNAL',o) else 'editor' if re.search(r'EDITOR(?!IAL)',o) else 'producer' if 'PRODUCER' in o else None
    if not j or float(amt)<=0 or re.match('2[0-9]Y',tp) or tp=='15C': continue
    if j=='editor' and re.search('VIDEO|PHOTO|GRAPHIC|DESIGN|PRODUCTION|TV |TELEV|PUZZLE|SOCIAL|LOG',o): j='other editor'
    if c=='C00401224': s='D' if tp.startswith('24') or 'EARMARK' in mt.upper() else None       # here the platform itself is the party
    elif c=='C00694323': s='R' if tp.startswith('24') else None
    elif memo=='X': s=None
    else:
        q=pty.get(c,''); s='D' if q in('DEM','DFL') else 'R' if q=='REP' else 'D' if oth=='C00401224' or 'ACTBLUE' in mt.upper() else 'R' if oth=='C00694323' or 'WINRED' in mt.upper() else None
    if not s: continue
    n=re.sub(r'[^A-Z, ]','',name.upper()); a=n.split(',')
    S['fox' if k=='fox' else 'major',j,(a[0].split() or [''])[0]+'/'+(a[1].split() or [''])[0][:3] if len(a)>1 else n][s=='R']+=1
T=collections.Counter()
for (g,j,_),(d,r) in S.items(): T[g,j,'both' if d and r else 'D' if d else 'R']+=1
P=collections.defaultdict(lambda:[0,0])
for (g,j,p),(d,r) in S.items(): P[g,p][0]+=d;P[g,p][1]+=r
for g in('major','fox'):
    v=[x for (gg,_),x in P.items() if gg==g]; print(g,'all newsroom: D',sum(1 for d,r in v if d and not r),'R',sum(1 for d,r in v if r and not d),'both',sum(1 for d,r in v if r and d))
    for j in('reporter','editor','other editor','producer'): print('   ',j,{x:T[g,j,x] for x in('D','R','both')})
