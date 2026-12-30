"""Step 3: from the private ledger to people without names. One line = one person at one kind of outlet and job. No name, no sum, no committee."""
import csv,sys,re,collections,random
W,OUT=sys.argv[1:3]
NL=re.compile(r'WRITER|WRITTER|AUTHOR|COLUMN|PHOTO|\bNEWS|MEDIA|BROADCAST|CRITIC|\bHOST|ANCHOR|EDITOR|JOURNAL|REPORT|PRODUC|CAMERA|VIDEO|RETIRED|NOT EMPL|UNEMPL|REQUEST|^N/?A$|NONE|CORRESP|PRESENT|METEOR|WEATHER|COMMENTAT|TALENT|PUBLISHER|TELEVISION|^TV|RADIO|FELLOW|INTERN\b|CARTOON|RESEARCH|DESK|FACT|HOMEMAKER|STUDENT|^SELF|ANALYST|CONTRIBUTOR|ESSAY|COMMUNICAT|PRESS',re.I)
P=collections.defaultdict(lambda:[0.,0.,0.])
for r in csv.DictReader(open(W+'/ledger.tsv',newline=''),delimiter='\t'):
    j=r['job']
    if j=='other':
        if not r['occupation'].strip() or NL.search(r['occupation']): continue   # near the newsroom, or no job given
        j='another job'
    a=int(r['gifts'])*float(r['amount']); q=r['party'].replace('lean','')
    P[r['person'],r['side'],r['outlet'],j,r['cycle']][0 if q=='D' else 1 if q=='R' else 2]+=a
ids={k:i for i,k in enumerate(random.Random(779).sample(sorted({k[0] for k in P}),len({k[0] for k in P})),1)}
rows=sorted((ids[k[0]],k[1],k[2],k[3],k[4],int(v[0]>0),int(v[1]>0),int(v[2]>0)) for k,v in P.items())
with open(OUT+'/people.tsv','w') as f:
    f.write('person\tgroup\toutlet\tjob\tcycle\tto_democrats\tto_republicans\tto_neither\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
S=collections.defaultdict(lambda:[0.,0.])
for k,v in P.items(): S[k[1],k[3]][0]+=v[0];S[k[1],k[3]][1]+=v[1]
with open(OUT+'/dollars.tsv','w') as f:
    f.write('group\tjob\tto_democrats\tto_republicans\n')
    for k,v in sorted(S.items()): f.write(f'{k[0]}\t{k[1]}\t{v[0]:.0f}\t{v[1]:.0f}\n')
used={r['receiver'] for r in csv.DictReader(open(W+'/ledger.tsv',newline=''),delimiter='\t') if r['party'].startswith('lean') and r['job']!='other'}
import os
A=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'lean_all.tsv')).read().splitlines()
open(OUT+'/committees_without_a_party.tsv','w').write('\n'.join([A[0]]+[l for l in A[1:] if l.split('\t')[0] in used])+'\n')
print(len(rows),'lines',len(ids),'people',len(used),'committees')
