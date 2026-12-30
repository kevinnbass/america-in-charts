"""Editors at Thomson Reuters whom the picture leaves out, by what they wrote as job. Arguments: a tab-separated file of the 2014 to 2026 lines (cycle, committee, type, name, state, zip, employer, job, amount, other_id, memo_cd, memo_text), a file of the 2008 to 2012 lines in the FEC's own form, a folder with the FEC's cm and cn files of 2008 to 2026. Prints counts only."""
import csv,sys,re,zipfile,collections
NEW,OLD,FEC=sys.argv[1:4]; cn={}; pty={}
for k in('cn','cm'):
    for y in range(2008,2027,2):
        for l in zipfile.ZipFile(f'{FEC}/{k}{y%100:02d}.zip').read(k+'.txt').decode('latin-1').splitlines():
            q=l.split('|')
            if k=='cn': cn[q[0]]=q[2]
            elif not pty.get(q[0]): pty[q[0]]=cn.get(q[14]) or q[10]
# joint funds that register without a party: Biden, Clinton, Obama; Ryan, Tafoya, Fitzpatrick
for c,p in(('C00744946','DEM'),('C00586537','DEM'),('C00494740','DEM'),('C00545947','REP'),('C00936112','REP'),('C00652644','REP')):
    if not re.search('DEM|DFL|REP',pty.get(c) or ''): pty[c]=p
rows=list(csv.reader(open(NEW,newline=''),delimiter='\t'))
for l in open(OLD,encoding='latin-1'):
    p=l.rstrip('\n').split('|')
    if 'REUTERS' in p[11].upper() and 'EDITOR' in p[12].upper(): rows.append(['old',p[0],p[5],p[7],p[9],p[10],p[11],p[12],p[14],p[15],p[18],p[19]])
def side(r):
    c,tp,oth,memo,mt=r[1],r[2],r[9],r[10],r[11].upper()
    if float(r[8])<=0 or re.match('2[0-9]Y',tp) or tp=='15C': return None
    if c in('C00401224','C00694323'): return ('D' if c=='C00401224' else 'R') if tp.startswith('24') or 'EARMARK' in mt else None
    if memo=='X': return None
    q=pty.get(c) or ''
    if re.search('DEM|DFL',q): return 'D'
    if 'REP' in q: return 'R'
    return 'D' if 'ACTBLUE' in mt or oth=='C00401224' else 'R' if 'WINRED' in mt or oth=='C00694323' else None
G=collections.defaultdict(set); J=collections.defaultdict(set)
for r in rows:
    if not re.search('THO',r[6].upper()): continue
    s=side(r)
    if not s: continue
    a=re.sub(r'[^A-Z, ]','',r[3].upper()).split(','); n=a[0].strip()+'/'+((a[1].split() or [''])[0][:4] if len(a)>1 else '')
    G[n].add(s); J[n].add(re.sub(r'\s+',' ',r[7].upper().strip()))
def kind(j): return 'law or tax in the job' if any(re.search('LEGAL|ATTOR|ATTY|LAW|TAX|CPA',x) for x in j) else 'only the word editor' if j<={'EDITOR'} else 'other editors'
T=collections.Counter((kind(J[n]),''.join(sorted(g))) for n,g in G.items())
print('job_at_thomson_reuters\tonly_to_democrats\tonly_to_republicans\tboth')
for k in('law or tax in the job','only the word editor','other editors'): print(k,T[k,'D'],T[k,'R'],T[k,'DR'],sep='\t')
