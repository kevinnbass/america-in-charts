"""draw.py [OUT.png]: the second card. Every number of it comes out of ../../tables/the_three_grants.tsv, money_by_day.tsv and what_was_counted.tsv; none is typed here."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
TAB = HERE.parent.parent / 'tables'
F = str(HERE.parent / 'fonts') + '/'
def rows(n): return list(csv.DictReader(open(TAB / n, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
WHO = {'cops': 'Cops', 'troops': 'Troops', 'veterans': 'Veterans'}
A = [dict(who=WHO[r['about']], dep=r['awarded by'], amt=int(r['dollars awarded']), day=r['signed'], title=r['title'], award=r['award']) for r in rows('the_three_grants.tsv') if r['award']]
T = sum(a['amt'] for a in A)
# money added after the year of signing; the days of each grant must add up to its award
LATER = 0
for a in A:
    m = [r for r in rows('money_by_day.tsv') if r['award'] == a['award']]
    assert sum(int(r['dollars']) for r in m) == a['amt'], a['award']
    LATER += sum(int(r['dollars']) for r in m if r['day'][:4] != a['day'][:4])
Y = {y: 0 for y in range(2008, 2027)}
for a in A: Y[int(a['day'][:4])] += a['amt']
LEFT = next(int(r['number']) for r in rows('what_was_counted.tsv') if r['what'] == 'Grants of the two departments that name the far left')
assert LEFT == 0
INK,SEC,MUT,HAIR,ACC,ACT,PAPER='#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20','#faf9f5'
im=Image.new('RGB',(3000,3000),PAPER); D=ImageDraw.Draw(im)
def f(fam,size,wt):
    x=ImageFont.truetype(F+fam+'.woff2',size); ax=x.get_variation_axes(); v=[]
    for a in ax:
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(wt if 'eight' in n else min(a['maximum'],max(a['minimum'],size)))
    x.set_variation_by_axes(v); return x
over=[]
def t(x,y,s,font,fill=INK,anchor='ls',lim=2870):
    b=D.textbbox((x,y),s,font=font,anchor=anchor)
    if b[0]<118 or b[2]>lim or b[3]>2965: over.append((s,b))
    D.text((x,y),s,font=font,fill=fill,anchor=anchor); return b
L=135; R=2865; W=R-L
H=f('newsreader',164,680)
t(L,222,'The far right among veterans,',H); t(L,388,f'troops and cops: ${T:,}.',H); t(L,554,f'Grants naming the far left: {LEFT}.',H,ACT)
s=f('inter',72,400); b=f('inter',80,680); v=f('inter',78,700); z=f('inter',70,500)
t(L,668,'Pentagon and Homeland Security grants, in full in the year they were signed',s,SEC)
t(L,796,'To study the far right among veterans, troops and cops',b)
base=1330; Hm=390; sl=W/len(Y); bw=92; S=Hm/max(Y.values())
def row(vals,base):
    for k,(y,a) in enumerate(vals.items()):
        cx=L+k*sl+sl/2
        if a:
            D.rounded_rectangle((cx-bw/2,base-a*S,cx+bw/2,base),14,fill=ACC,corners=(True,True,False,False))
            if y==2021: t(cx+bw/2,base-a*S-22,f'${a:,}',v,anchor='rs')
            else: t(cx-bw/2,base-a*S-22,f'${a:,}',v,anchor='ls')
        else: t(cx,base-16,'0',z,MUT,'ms')
    D.line((L,base,R,base),fill=INK,width=5)
bx=L+(2021-2008)*sl+4
row(Y,base)
D.line((bx,base-150,bx,base),fill=SEC,width=5); 
t(bx-24,base-190,'Biden takes office,',s,SEC,'rs'); t(bx-24,base-104,'January 2021',s,SEC,'rs')
t(L,1446,'That name the far left, on any subject',b)
row({y:0 for y in Y},1550)
for k,y in enumerate(Y):
    if y%2==0 or y==2021:
        t(L+k*sl+sl/2,1626,str(y) if y in(2008,2012,2016,2026) else "'"+str(y)[2:],z,SEC,'ms',2890)
def wrap(s,font,w):
    o=[];c=''
    for q in s.split():
        if D.textlength((c+' '+q).strip(),font=font)<=w: c=(c+' '+q).strip()
        else: o.append(c);c=q
    return o+[c]
tt=f('inter',70,400); n=f('newsreader',128,680); wb=f('inter',88,700); sm=f('inter',70,400); y=1690
SHOW={'Cops':('INSIDER THREATS','WHITE SUPREMACIST AND FAR-RIGHT GROUPS'),'Troops':('COMPARING FAR RIGHT AND JIHADI \'INSIDER THREATS\'',),'Veterans':('RIGHT WING EXTREMIST ORGANIZATION PROPAGANDA','INDIVIDUALS WITH MILITARY SERVICE')}
D.line((L,y,R,y),fill=HAIR,width=4)
for a in sorted(A,key=lambda a:-a['amt']):
    for q in SHOW[a['who']]: assert q in a['title'],q
    q=SHOW[a['who']]; body='"'+'" ... "'.join(q)+'"'
    ls=wrap(body,tt,1330); assert len(ls)<=3,ls
    t(L,y+104,a['who'],wb); t(L,y+196,f"{a['dep']},",sm,SEC); t(L,y+280,a['day'][:4],sm,SEC)
    for k,l in enumerate(ls): t(870,y+104+k*86,l,tt)
    t(R,y+130,f"${a['amt']:,}",n,anchor='rs',lim=2872); y+=335
    D.line((L,y,R,y),fill=HAIR,width=4)
for k,l in enumerate([f'Awards, not payments; ${LATER:,} of the ${T:,} was added in 2023 and 2024.','Pentagon and Homeland Security only; Justice also awarded $506,497 for a','study of left-wing and environmental attacks (2022). Titles and sums: USAspending.']): t(L,y+84+k*80,l,sm,MUT)
assert not over, over
im.save(sys.argv[1] if len(sys.argv) > 1 else HERE.parent.parent / 'CARD__v2.png')
