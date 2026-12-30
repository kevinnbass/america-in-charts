"""The widest count: everybody at the 13 companies with "editor" in the job, video, production and law included. Arguments: folder with the lines, folder with the FEC's cm and cn files. Prints counts only.
Lines: 2004 to 2012 from the FEC's zips (old04.psv ...: lines with the word editor), 2014 to 2026 one file an outlet, asked by employer as in second.sh with the job word 'editor'."""
import csv,sys,re,zipfile,collections,os
W,FEC=sys.argv[1:3]; csv.field_size_limit(10**9); pty={};cand={}
Y=range(2004,2027,2)
for k in('cn','cm'):
    for y in Y:
        for l in zipfile.ZipFile(f'{FEC}/{k}{y%100:02d}.zip').read(k+'.txt').decode('latin-1').splitlines():
            q=l.split('|')
            if k=='cn': cand[q[0]]=q[2]
            else: pty[q[0]]=cand.get(q[14]) or q[10]
WHAT={'nyt':r'NEW YORK TIMES|N\.?Y\.? TIMES|NYTIMES|^NYT\b','wapo':'WASHINGTON POST|WASH POST','npr':r'NATIONAL PUBLIC RADIO|\bNPR\b','bloomberg':'BLOOMBERG','cnn':r'\bCNN|CABLE NEWS NETWORK','wsj':r'WALL STREET JOURNAL|DOW JONES|^WSJ','latimes':r'LOS ANGELES TIMES|\bL\.?A\.? TIMES','ap':r'ASSOCIATED PRESS|^AP$','usat':'USA TODAY|GANNETT','reuters':'REUTERS','nbc':r'NBC','abc':r'\bABC\b|\bABC ?NEWS','cbs':r'\bCBS'}
def rows():
    for k in WHAT:
        f=f'{W}/{k}.tsv'
        if os.path.exists(f):
            for r in csv.reader(open(f,newline=''),delimiter='\t'): yield k,r[1],r[2],r[4],r[6],r[7],r[8],r[9],r[10],r[11],r[12]
    for y in range(2004,2013,2):
        for l in open(f'{W}/old{y%100:02d}.psv',encoding='latin-1'):
            p=l.rstrip('\n').split('|')
            for k,x in WHAT.items():
                if re.search(x,p[11].upper()): yield k,p[0],p[5],p[7],p[11],p[12],p[14],p[15],p[18],p[19],p[20]; break
P=collections.defaultdict(lambda:[0,0]); seen=set(); TR=set(); NTR=set(); X=re.compile(r'\bSELF|RETIRED|HEALTH ?CARE|GANNETT (BLOG|FLEM)|\bABC (SUPPLY|HOME|CARPET|FINE|LIQUOR|STORE|BUS|NURS|LEGAL|CHILD|LEARN|UNIFIED|CLIO)|ABC-CLIO')
for k,c,tp,name,emp,occ,amt,oth,memo,mt,sid in rows():
    e,o=emp.upper(),occ.upper()
    if sid in seen or not re.search(WHAT[k],e) or 'EDITOR' not in o or X.search(e) or 'RETIRED' in o: continue
    seen.add(sid)
    if float(amt)<=0 or re.match('2[0-9]Y',tp) or tp=='15C': continue
    if c=='C00401224': s='D' if tp.startswith('24') or 'EARMARK' in mt.upper() else None
    elif c=='C00694323': s='R' if tp.startswith('24') or 'EARMARK' in mt.upper() else None
    elif memo=='X': s=None
    else:
        q=pty.get(c,''); s='D' if q in('DEM','DFL') else 'R' if q=='REP' else 'D' if oth=='C00401224' or 'ACTBLUE' in mt.upper() else 'R' if oth=='C00694323' or 'WINRED' in mt.upper() else None
    if not s: continue
    a=re.sub(r'[^A-Z, ]','',re.sub(r'\b(MR|MRS|MS|DR)\b\.?','',name.upper())).split(','); n=a[0].strip()+'/'+((a[1].split() or [''])[0][:4] if len(a)>1 else '')
    P[n][s=='R']+=1; (TR if k=='reuters' and re.search('THOM|THO',e) else NTR).add(n)
def c(S): v=[P[n] for n in S]; return sum(1 for d,r in v if d and not r),sum(1 for d,r in v if r and not d),sum(1 for d,r in v if d and r)
print('who\tonly_to_democrats\tonly_to_republicans\tboth')
for n,S in(('everybody at the 13 with "editor" in the job',TR|NTR),('of these, at Thomson Reuters',TR),('everybody but Thomson Reuters',NTR)): print(n,*c(S),sep='\t')
