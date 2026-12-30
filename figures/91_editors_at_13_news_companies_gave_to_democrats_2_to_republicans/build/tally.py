"""Step 2: from gifts.tsv to one line a gift (receiver, party, dollars) and one line a person and cycle. Names stay in the private files."""
import csv,sys,re,zipfile,io,collections,os
csv.field_size_limit(10**9)
W=sys.argv[1]; FEC=sys.argv[2]
cm={};cn={};byname={}
nm=lambda s:re.sub(r'[^A-Z0-9]','',s.upper())
for y in range(2004,2027,2):
    yy='%02d'%(y%100)
    for l in zipfile.ZipFile(f'{FEC}/cn{yy}.zip').read('cn.txt').decode('latin-1').splitlines():
        p=l.split('|'); cn[y,p[0]]=p[2]; cn.setdefault(p[0],p[2]); 
    for l in zipfile.ZipFile(f'{FEC}/cm{yy}.zip').read('cm.txt').decode('latin-1').splitlines():
        p=l.split('|'); cm[y,p[0]]=p; cm.setdefault(p[0],p); byname[y,nm(p[1])]=p[0]
LEAN={}   # committees that file no party: see lean.tsv (made by lean.py), each with its reason
lp=os.path.join(os.path.dirname(os.path.abspath(__file__)),'lean_all.tsv')
if os.path.exists(lp):
    for l in open(lp).read().splitlines()[1:]:
        a=l.split('\t'); LEAN[a[0]]=a[2]
CON={'C00401224':'ActBlue','C00694323':'WinRed'}
D={'DEM','DFL','DNL'};
def party(y,c):
    p=cm.get((y,c)) or cm.get(c)
    if not p: return 'none','?'
    cand=p[14]; q=''
    if cand: q=cn.get((y,cand)) or cn.get(cand) or ''
    how='candidate' if q else 'committee'
    q=q or p[10]
    if q in D: return 'D',how
    if q=='REP': return 'R',how
    if q in ('','UNK','NNE','NON','N','W','OTH') : 
        return ('lean'+LEAN[c],'lean') if c in LEAN else ('none','PAC')
    return 'other',how
REF=re.compile(r'^2[0-9]Y$|^4\dY?$')
def earm(r):
    m=re.search(r'\b(C\d{8})\b',r['memo_text'] or '')
    if m and m.group(1)!=r['cmte_id']: return m.group(1)
    m=re.search(r'EARMARK\w*[ :]*(?:TO|FOR)?:? *(.+)',(r['memo_text'] or '').upper())
    if m: return byname.get((int(r['cycle']),nm(re.sub(r'\(.*','',m.group(1)))))
def person(name,state):
    a,_,b=name.upper().partition(',')
    b=re.sub(r'\b(MR|MRS|MS|DR|MISS)\b\.?','',b).strip()
    a=re.sub(r'\b(JR|SR|II|III|IV)\b\.?','',a)
    f=re.sub(r'[^A-Z]','',(b.split() or [''])[0])
    return re.sub(r'[^A-Z]','',a)+'|'+f   # last and first name; the state is left out, so a person who moved is still one
n=collections.Counter(); G=collections.defaultdict(lambda:[0,0]); info={}
for r in csv.DictReader(open(W+'/gifts.tsv',newline=''),delimiter='\t'):
    y=int(r['cycle']); 
    try: amt=float(r['transaction_amt'])
    except ValueError: n['no amount']+=1; continue
    if REF.match(r['transaction_tp']) or amt<=0: n['refund or not above zero']+=1; continue
    if r['entity_tp'] not in ('IND','','CAN'): n['not a person '+r['entity_tp']]+=1; continue
    if r['transaction_tp']=='15C': n['own campaign']+=1; continue
    c=r['cmte_id']; o=r['other_id'] if re.match(r'C\d{8}$',r['other_id'] or '') else ''
    side=0
    if c in CON or r['transaction_tp'] in ('24T','24I'):
        rec=o if (o and o!=c) else earm(r)
        if not rec:
            if c in CON:
                if 'EARMARK' in (r['memo_text'] or '').upper(): n['earmark without a findable receiver '+CON[c]]+=1; rec='?'+CON[c]
                else: n['tip to '+CON[c]]+=1; continue
            else: rec=c
        via=CON.get(c,'other conduit')
    else:
        if r['memo_cd']=='X': n['memo line']+=1; continue
        rec=c
        m=(r['memo_text'] or '').upper()
        if r['transaction_tp'].endswith('E') or 'EARMARK' in m or 'WINRED' in m or 'ACTBLUE' in m or o in CON: side=1; via=CON.get(o) or ('WinRed' if 'WINRED' in m else 'ActBlue' if 'ACTBLUE' in m else 'conduit')
        else: side=None; via='direct'
    pid=person(r['name'],r['state'])
    k=(y,pid,r['outlet'],r['side'],r['job'],rec,amt)
    if side is None: k=k+('direct',); G[k][0]+=1
    else: k=k+('conduit',); G[k][side]+=1
    info.setdefault(k,(via,r['employer'],r['occupation'],r['sub_id']))
with open(W+'/ledger.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow('cycle person outlet side job receiver receiver_name party how amount gifts way via employer occupation sub_id'.split())
    for k,v in G.items():
        y,pid,ou,si,jo,rec,amt,way=k
        p,how=party(y,rec) if not rec.startswith('?') else ('none','earmark not found')
        nmx=(cm.get((y,rec)) or cm.get(rec) or ['','?'])[1]
        i=info[k]; w.writerow([y,pid,ou,si,jo,rec,nmx,p,how,amt,max(v),way]+list(i))
        n['gifts']+=max(v); n['shown twice, by conduit and receiver']+=min(v)
print(sorted(n.items()))
