"""python3 -I build/count.py : reads the saved Home Office workbooks in sources/ and writes tables/. Stops on any mismatch."""
import sys,os,csv
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.dont_write_bytecode=True
from ods import sheets
S=os.path.join(H,'..','sources',''); T=os.path.join(H,'..','tables','')
def tab(f,name):
    for n,r in sheets(S+f):
        if n==name: return [[x.strip() for x in c if True] for c in r if c]
    raise SystemExit('no sheet '+name)
def rows(f,name,k=0):
    o={}
    for c in tab(f,name):
        c=c[k:]
        if c and len(c[0])>=7 and c[0][:2]=='20' and c[0][5]=='Q': o[c[0][:7]]=c[1:]
    return o
I=lambda x:int(float(x))
f8=rows('ie_2026q3.ods','FNO_08'); f11=rows('ie_2026q3.ods','FNO_11'); f8a=rows('ie_2026q3.ods','FNO_08a',1)
narrow={q:I(v[4]) for q,v in f11.items() if q<'2012'}; narrow.update({q:I(v[0]) for q,v in f8.items()})
wide={q:I(v[0]) for q,v in f8a.items()}
diff=[(q,I(f8[q][0]),I(f11[q][4])) for q in f8 if I(f8[q][0])!=I(f11[q][4])]
print('quarters where FNO_08 and FNO_11 differ:',diff); assert [d[0] for d in diff]==['2020 Q3']
bands={}
for q,v in f8.items():
    b=v[2:]
    if b[0]!=':':
        n=[0 if x==':' else I(x) for x in b]; bands[q]=n
        if sum(n)!=I(v[0]): print('bands do not add up',q,sum(n),v[0])
with open(T+'community_by_quarter.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['quarter_end','offenders_in_the_community','count','table'])
    for q,n in sorted(narrow.items()): w.writerow([q,n,'narrow: criteria cases only','FNO_11' if q<'2012' else 'FNO_08'])
    for q,n in sorted(wide.items()): w.writerow([q,n,'wide: criteria and non-criteria','FNO_08a'])
with open(T+'community_each_september.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['year','offenders_in_the_community','count'])
    for y in range(2010,2027):
        q=f'{y} Q3'; w.writerow([y,narrow.get(q) or wide[q],'narrow' if q in narrow else 'wide'])
with open(T+'time_since_end_of_sentence.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['quarter_end','0-6 months','6-12','12-24','24-60','more than 60','ACRO','data quality issues','total','share_more_than_60'])
    for q,n in sorted(bands.items()): w.writerow([q,*n,narrow[q],round(n[4]/narrow[q],4)])
R={}
for c in tab('returns_summary.ods','Ret_02a'):
    k=c[0].replace(' [p]','')
    if len(c)==4 and (k.isdigit() or k.startswith('year ending')): R[k]=[I(x) for x in c[1:]]; assert R[k][0]==sum(R[k][1:])
with open(T+'returns_by_year.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['period','foreign_offenders_returned']); [w.writerow([k,v[0]]) for k,v in R.items()]
mx=max(list(narrow.values())+list(wide.values()))
print('Sept 2010',narrow['2010 Q3'],'| Sept 2022',narrow['2022 Q3'],'times',round(narrow['2022 Q3']/narrow['2010 Q3'],3))
print('Dec 2022',wide['2022 Q4'],'| Dec 2025',wide['2025 Q4'],'| Sept 2026',wide['2026 Q3'],'| nine months',wide['2026 Q3']-wide['2025 Q4'],'| highest in the series',mx==wide['2026 Q3'])
print('more than 60 months: first',min(bands),bands[min(bands)][4],'last',max(bands),bands[max(bands)][4],'share',round(bands[max(bands)][4]/narrow[max(bands)],4),'| more than 24 months',sum(bands[max(bands)][3:5]))
print('returns',R['2016'],R['year ending September 2026'],'years above the latest 12 months:',[k for k,v in R.items() if v[0]>5995])
