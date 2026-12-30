"""cards.py : draws the card from california_and_florida_2007_2025.tsv (needs Pillow). card(rows) gives the picture."""
import csv,os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))
PAPER,INK,INK2,MUTED,LINE,PANEL,ACC,ACCD='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#eeebe2','#c96442','#9a3e20'
S=2; W=3000; M=135
def font(kind,size,wt):
    f=ImageFont.truetype(H+'/fonts/'+('newsreader' if kind=='n' else 'inter')+'.woff2',round(size*S))
    ax=[(a.get('name',b''),a) for a in f.get_variation_axes()]; v=[]
    for n,a in ax:
        n=n.decode() if isinstance(n,bytes) else n
        v.append(wt if 'eight' in n else max(a['minimum'],min(a['maximum'],size)))
    f.set_variation_by_axes(v); return f
class C:
    def __init__(s,h): s.h=h; s.im=Image.new('RGB',(W*S,h*S),PAPER); s.d=ImageDraw.Draw(s.im)
    def t(s,x,y,txt,kind='i',size=78,wt=400,fill=INK,anchor='ls'):
        f=font(kind,size,wt); s.d.text((x*S,y*S),txt,font=f,fill=fill,anchor=anchor)
        b=s.d.textbbox((x*S,y*S),txt,font=f,anchor=anchor); assert b[0]>=0 and b[2]<=(W-60)*S,(txt,b[2]/S); return b[2]/S
    def r(s,x0,y0,x1,y1,fill): s.d.rectangle([x0*S,y0*S,x1*S,y1*S],fill=fill)
    def l(s,p,fill,w,dash=None):
        q=[(x*S,y*S) for x,y in p]
        if dash:
            (x0,y0),(x1,y1)=q; n=((x1-x0)**2+(y1-y0)**2)**.5; k=0
            while k<n:
                e=min(n,k+dash*S); s.d.line([(x0+(x1-x0)*k/n,y0+(y1-y0)*k/n),(x0+(x1-x0)*e/n,y0+(y1-y0)*e/n)],fill=fill,width=round(w*S)); k+=2*dash*S
            return
        s.d.line(q,fill=fill,width=round(w*S),joint='curve')
        for x,y in q: s.o(x/S,y/S,w/2,fill)
    def o(s,x,y,r,fill): s.d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=fill)
    def head(s,k,lines,sub,size=182):
        s.t(M,165,k,size=70,wt=600,fill=MUTED); s.r(M,205,W-M,209,LINE); y=230
        for x in lines: y+=size*1.08; s.t(M,y,x,'n',size,650)
        s.t(M,y+140,sub,size=82,fill=INK2); return y+140
    def foot(s,bold,src):
        y=s.h-95-88*(len(src)-1); 
        for i,x in enumerate(src): s.t(M,y+88*i,x,size=70,fill=MUTED)
        s.t(M,y-108,bold,size=76,wt=600,fill=INK2); s.r(M,y-215,W-M,y-211,LINE)
    def picture(s): return s.im.resize((W,s.h),Image.LANCZOS)
def table(): return list(csv.DictReader(open(H+'/california_and_florida_2007_2025.tsv',encoding='utf-8'),delimiter='\t'))
def ser(T,k): return {int(r['year']):float(r[k]) for r in T if r[k] not in('','not comparable')}
def path(c,s,X,Y,col,w):
    a=[(X(y),Y(v)) for y,v in s.items() if y<=2020]; b=[(X(y),Y(v)) for y,v in s.items() if y>=2022]
    c.l([a[-1],b[0]],col,w*.6,24); c.l(a,col,w); c.l(b,col,w)
def years(c,X,y):
    for q in(2007,2010,2015,2020,2025): c.t(X(q),y,str(q),size=80,fill=INK2,anchor='ms')
def card(T):
    down,up=(abs(float(T[-1][k])) for k in ('FL_change_pct','CA_change_pct'))
    c=C(3500); top=c.head('HOMELESS PEOPLE COUNTED EACH JANUARY',['Homelessness since 2007:','Florida down %.0f%%. California up %.0f%%.'%(down,up)],'Change since 2007 in the number of homeless people',150)
    x0,x1=360,2130; y0,y1=top+190,2930
    X=lambda y:x0+(x1-x0)*(y-2007)/18; Y=lambda v:y0+(y1-y0)*(45-v)/105
    c.r(X(2018.5),y0-60,X(2023.5),y1,PANEL)
    for v in(40,20,0,-20,-40,-60):
        c.r(x0,Y(v)-2,x1,Y(v)+2,MUTED if v==0 else LINE); c.t(x0-40,Y(v)+(27 if v>-60 else 5),('+%d%%'%v if v>0 else '%d%%'%v if v==0 else '\u2212%d%%'%-v),size=74,fill=MUTED,anchor='rs')
    for i,x in enumerate(('California sets','aside nearly','$24 billion')): c.t(X(2021),Y(-2)+82+i*92,x,size=74,wt=700 if i==2 else 400,fill=INK2,anchor='ms')
    ca,fl=ser(T,'CA_change_pct'),ser(T,'FL_change_pct')
    path(c,fl,X,Y,INK,24); path(c,ca,X,Y,ACC,24)
    for s,col in((ca,ACC),(fl,INK)): c.o(X(2025),Y(s[2025]),34,col)
    c.o(X(2007),Y(0),30,INK2)
    n=T[-1]; b=T[0]
    for nm,s,col,k in(('California',ca,ACCD,'CA_people'),('Florida',fl,INK,'FL_people')):
        y=Y(s[2025]); c.t(x1+85,y-40,nm,size=120,wt=700,fill=col); c.t(x1+85,y+110,('+' if s[2025]>0 else '\u2212')+'%.0f%%'%abs(s[2025]),size=150,wt=700,fill=col)
        c.t(x1+85,y+215,'{:,}'.format(int(b[k])),size=76,fill=INK2); c.t(x1+85,y+305,'to {:,}'.format(int(n[k])),size=76,fill=INK2)
    years(c,X,y1+110)
    c.foot('$24 billion: for homelessness and housing, July 2018 to June 2023.',['Sources: HUD, one-night counts, 2007 to 2025; California State Auditor, 2024.','Dashed: no full count in January 2021.']); return c.picture()
