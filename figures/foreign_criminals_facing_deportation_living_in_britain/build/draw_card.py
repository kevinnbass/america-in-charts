"""python build/draw_card.py : draws CARD.png from tables/community_each_september.csv (Pillow, fonts in build/fonts)."""
import csv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
W,H=3000,3080; L,Rr=100,2900
PAPER,INK,GREY,TXT,RUST=(251,250,246),(20,20,18),(200,193,178),(84,82,76),(184,50,26)
im=Image.new('RGB',(W,H),PAPER); g=ImageDraw.Draw(im)
def font(n,w,serif=False):
    f=ImageFont.truetype(str(R/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')),n)
    ax=[a['name'].decode() if isinstance(a['name'],bytes) else a['name'] for a in f.get_variation_axes()]
    d=f.get_variation_axes()
    f.set_variation_by_axes([w if 'eight' in n_ else (min(a['maximum'],max(a['minimum'],n)) if 'ptical' in n_ else a['default']) for n_,a in zip(ax,d)])
    return f
def text(x,y,s,f,c=INK,a='ls'):
    b=g.textbbox((x,y),s,font=f,anchor=a); assert b[0]>=60 and b[2]<=W-60,(s,b)
    g.text((x,y),s,font=f,fill=c,anchor=a); return b
t=font(226,620,True)
text(L-6,290,'22,571 foreign criminals',t,RUST)
text(L-6,515,'facing deportation from',t); text(L-6,740,'Britain are not locked up',t)
text(L,880,"The government’s own count, at the end of each September",font(80,440),TXT)
D=[(int(r['year']),int(r['offenders_in_the_community']),r['count']) for r in csv.DictReader(open(R/'tables/community_each_september.csv'))]
BASE,TOP=2440,1250; k=(BASE-TOP)/D[-1][1]; GAP=50; P=(Rr-L-GAP)/len(D); G=24  # GAP parts the two counts
num=font(92,700); big=font(210,760)
for i,(y,n,c) in enumerate(D):
    x0=L+i*P+G/2+(GAP if c=='wide' else 0); x1=x0+P-G; last=i==len(D)-1
    g.rectangle([round(x0),round(BASE-n*k),round(x1),BASE],fill=RUST if c=='wide' else GREY)
    if y in(2010,2022): text(x1 if y==2022 else x0,BASE-n*k-34,f'{n:,}',num,INK,'rs' if y==2022 else 'ls')
    if y==2023: text(x1,BASE-n*k-34,f'{n:,}',num,RUST,'rs')
    if last: text(x1,BASE-n*k-50,f'{n:,}',big,RUST,'rs')
    if y in(2010,2014,2018,2022,2026): text((x0+x1)/2,BASE+100,str(y),font(82,560),INK,'ms')
g.line([L,BASE,Rr,BASE],fill=INK,width=5)
xb=L+13*P; xw=xb+GAP
g.line([L+G/2,BASE+150,xb-G/2,BASE+150],fill=GREY,width=12); g.line([xw+G/2,BASE+150,Rr-G/2,BASE+150],fill=RUST,width=12)
text(L+G/2,BASE+245,'First count',font(76,560),TXT); text(Rr-G/2,BASE+245,'Wider count, from 2023',font(76,560),RUST,'rs')
f=font(66,440)
text(L,2795,'The wider count adds people Britain is trying to remove under a second law.',f,TXT)
text(L,2880,'In 2026 a new sentencing law added more. Some can’t be removed any time soon.',f,TXT)
text(L,2990,'Source: UK Home Office, Immigration Enforcement data, July to September 2026',font(60,430),(110,107,100))
im.save(R/'CARD.png',optimize=True)
