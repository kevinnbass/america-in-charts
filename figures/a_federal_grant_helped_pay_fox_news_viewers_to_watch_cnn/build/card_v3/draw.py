"""Draws CARD__v3.png from tables/who_was_offered_pay.tsv and tables/quotations.tsv: python3 -IB build/card_v3/draw.py OUT.png"""
import csv,re,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2]
F=str(ROOT/'build/fonts')+'/'
def table(n): return list(csv.DictReader(open(ROOT/'tables'/(n+'.tsv'),encoding='utf-8',newline=''),delimiter='\t',quoting=csv.QUOTE_NONE))
N,ZERO=[int(r['people']) for r in table('who_was_offered_pay')]
W={r['what']:r['exact words'] for r in table('quotations')}
if N!=int(re.search(r'n = (\d+) individuals to a treatment group',W['who was offered the pay'])[1]): sys.exit('the table and the study differ')
Q=W['the move left']
INK,SEC,MUT,HAIR,ACC,ACT,PAPER,YEL='#141413','#4a4843','#77736a','#c9c4b6','#c96442','#9a3e20','#faf9f5','#ffe27a'
WI,HE=3000,2670
im=Image.new('RGB',(WI,HE),PAPER); D=ImageDraw.Draw(im)
def f(fam,size,wt):
    x=ImageFont.truetype(F+fam+'.woff2',size); v=[]
    for a in x.get_variation_axes():
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(wt if 'eight' in n else min(a['maximum'],max(a['minimum'],size)))
    x.set_variation_by_axes(v); return x
over=[]
def t(x,y,s,font,fill=INK,anchor='ls'):
    b=D.textbbox((x,y),s,font=font,anchor=anchor)
    if b[0]<118 or b[2]>2880 or b[3]>HE-40: over.append((s,b))
    D.text((x,y),s,font=font,fill=fill,anchor=anchor); return b
L,R=135,2865
H=f('newsreader',150,680)
t(L,250,'Only Fox viewers were paid to switch,',H,ACT); t(L,440,'and their move left was "moderation"',H)
s=f('inter',74,400); b=f('inter',84,680); v=f('newsreader',190,680)
t(L,590,'A study by researchers at Yale and Berkeley, helped by a federal grant, 2020',s,SEC)
# bars, one scale, both from the same zero line
BW=2300; S=BW/N; h=150
t(L,790,'Fox News viewers offered $15 an hour to watch CNN',b)
D.rounded_rectangle((L,835,L+N*S,835+h),18,fill=ACC,corners=(False,True,True,False)); t(L+N*S+36,835+h-12,str(N),v)
t(L,1130,'CNN viewers offered pay to watch Fox',b)
t(L+ZERO*S+36,1175+h-12,str(ZERO),v)
for a in (835,1175): D.line((L,a-12,L,a+h+12),fill=INK,width=6)   # the zero line of both rows
# the passage
t(L,1500,'What the study wrote when their views moved left',b)
q=f('newsreader',114,500); top=1555
words=('"'+Q+'"').split(); lines=[[]]
for w in words:
    if D.textlength(' '.join(lines[-1]+[w]),font=q)>R-L-150: lines.append([])
    lines[-1].append(w)
lh=166; bot=top+70+lh*len(lines)+30
D.rectangle((L,top,R,bot),fill='#ffffff',outline=HAIR,width=5)
MARK={'moderation','leftwards','shifts)'}
seen=set()
for k,l in enumerate(lines):
    y=top+60+lh*k+108
    x=L+75
    for i,w in enumerate(l):
        core=w.strip('"'); wd=D.textlength(w,font=q)
        if core in MARK:
            seen.add(core); c=w.rstrip(')'); e=D.textlength(c,font=q)
            if core=='leftwards' and i+1<len(l): e=D.textlength('leftwards ',font=q)
            D.rectangle((x-8,y-100,x+e+(8 if core!='leftwards' or i+1==len(l) else 0),y+36),fill=YEL)
        x+=D.textlength(w+' ',font=q)
    x=L+75
    for w in l: D.text((x,y),w,font=q,fill=INK,anchor='ls'); x+=D.textlength(w+' ',font=q)
assert seen==MARK
sm=f('inter',62,400); y=bot+105
for l in ['The study says that the budget was too small for a second network. Yale says that Fox was',
          'picked because the president was a Republican. The changes had largely faded two months',
          'later. The grant paid for part of the work. Broockman and Kalla, Dec. 15, 2023, PDF pages',
          '1, 6, 10, 13, 31; YaleNews, April 13, 2022. Set in our type, our yellow.']:
    t(L,y,l,sm,MUT); y+=84
if over: sys.exit('text runs over the edge: '+str(over))
im.save(sys.argv[1])
