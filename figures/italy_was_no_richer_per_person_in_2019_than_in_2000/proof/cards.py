import os
from PIL import Image,ImageDraw,ImageFont
import data as d
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H,'..','out')
PAPER,INK,INK2,MUTED,LINE,ACC,ACCT,SLATE,GREY='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20','#275a82','#b3ada0'
WD,MX,SS=3000,140,2
def font(sz,w=400,serif=False):
    f=ImageFont.truetype(os.path.join(H,'fonts','newsreader.woff2' if serif else 'inter.woff2'),int(sz*SS)); v=[]
    for a in f.get_variation_axes():
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(w if 'eight' in n else min(a['maximum'],max(a['minimum'],sz/4)))
    f.set_variation_by_axes(v); return f
class Card:
    def __init__(s,h): s.h=h; s.im=Image.new('RGB',(WD*SS,h*SS),PAPER); s.d=ImageDraw.Draw(s.im)
    def t(s,x,y,txt,sz,w=400,c=INK,serif=False,a='ls',halo=0):
        assert sz>=70; f=font(sz,w,serif); wd=f.getlength(txt)/SS; l=x-(wd if a[0]=='r' else wd/2 if a[0]=='m' else 0)
        assert l>=60 and l+wd<=WD-60 and y<=s.h-30,(txt,l,l+wd,y)
        s.d.text((x*SS,y*SS),txt,font=f,fill=c,anchor=a,stroke_width=halo*SS,stroke_fill=PAPER); return wd
    def rect(s,x0,y0,x1,y1,c): s.d.rectangle([x0*SS,min(y0,y1)*SS,x1*SS,max(y0,y1)*SS],fill=c)
    def line(s,p,c,w): s.d.line([(x*SS,y*SS) for x,y in p],fill=c,width=int(w*SS),joint='curve')
    def dot(s,x,y,r,c):
        for q,k in((r+8,PAPER),(r,c)): s.d.ellipse([(x-q)*SS,(y-q)*SS,(x+q)*SS,(y+q)*SS],fill=k)
    def head(s,kick,title,sub):
        x=MX
        for ch in kick.upper(): x+=s.t(x,170,ch,70,600,MUTED)+7
        s.rect(MX,212,WD-MX,216,LINE); y=400; z=200
        while max(font(z,650,True).getlength(l) for l in title)/SS>WD-2*MX: z-=2
        for l in title: s.t(MX,y,l,z,650,INK,True); y+=int(z*1.06)
        y-=int(z*1.06)-145
        for l in sub: s.t(MX,y,l,84,400,INK2); y+=108
    def foot(s,text):
        f=font(70); L=['']
        for w in text.split():
            q=(L[-1]+' '+w).strip(); L=L[:-1]+[q] if f.getlength(q)/SS<=WD-2*MX else L+[w]
        y=s.h-70-94*(len(L)-1); s.rect(MX,y-112,WD-MX,y-108,LINE)
        for l in L: s.t(MX,y,l,70,400,MUTED); y+=94
    def save(s,f): s.im.resize((WD,s.h),Image.LANCZOS).save(os.path.join(OUT,f),optimize=True); print(f,WD,s.h,round(s.h/WD,3))
G0=lambda k,y:d.grow(d.C,k,2000,y)
sg=lambda v:'0%' if round(v)==0 else f'{round(v):+d}%'
def card():
    c=Card(3500); c.head('Output per person, 1970 to 2025',['Italy was no richer per person','in 2019 than in 2000'],['Output per person compared with the year 2000, after inflation'])
    X0,X1,T,B=MX+230,WD-640,1010,2990; fx=lambda y:X0+(y-1970)/55*(X1-X0); fy=lambda v:T+(42-v)/96*(B-T)
    for v in(40,20,-20,-40): c.rect(X0,fy(v)-1.5,X1,fy(v)+1.5,LINE); c.t(MX,fy(v)+26,f'{v:+d}%',72,400,MUTED)
    c.t(MX,fy(0)+26,'2000',72,700,INK2); c.rect(X0,fy(0)-3,X1,fy(0)+3,INK2)
    for y in(2000,2019): c.line([(fx(y),T),(fx(y),B)],GREY,4)
    for k,col in(('USA',INK),('ITA',ACC)): c.line([(fx(y),fy(G0(k,y))) for y in d.YEARS],col,22)
    for k,col in(('USA',INK),('ITA',ACC)):
        for y in(2000,2019,2025): c.dot(fx(y),fy(G0(k,y)),30,INK if y==2000 else col)
    c.t(fx(2019)-45,fy(G0('USA',2019))-40,sg(G0('USA',2019)),130,700,INK,a='rs',halo=12)
    c.t(fx(2019)-40,fy(0)+355,sg(G0('ITA',2019)),190,650,ACCT,True,a='rs',halo=12)
    for k,n,col in(('USA','America',INK),('ITA','Italy',ACCT)):
        y=fy(G0(k,2025)); c.t(X1+50,y+50,sg(G0(k,2025)),190,650,col,True); c.t(X1+50,y+165,n,104,700,col)
    for y in(1970,1980,1990,2000,2010,2019): c.t(fx(y),B+100,str(y),80,600 if y in(2000,2019) else 400,INK if y in(2000,2019) else MUTED,a='ms')
    c.t(fx(2025)+40,B+100,'2025',80,600,INK,a='ms')
    e,f=[round(d.gap(d.N,'ITA',y)) for y in(2000,2025)]
    c.foot(f"Source: OECD, GDP per capita, volume, constant PPPs, opened Dec. 30, 2026. With each year's own prices Italy was {e}% behind America in 2000 and {f}% behind in 2025.")
    c.save('CARD.png')
SRC=lambda:"Source: OECD, GDP per capita, volume, constant PPPs, opened Dec. 30, 2026. With each year's own prices Italy was {}% behind America in 2000 and {}% behind in 2025.".format(*[round(d.gap(d.N,'ITA',y)) for y in(2000,2025)])
def spare1():
    c=Card(3500); c.head('Output per person, 2000 to 2025',[f"America got {round(G0('USA',2019))}% richer per person","in 19 years. Italy got 0%."],['Output per person compared with the year 2000, after inflation'])
    X0,X1,T,B=MX+230,WD-640,1010,2990; fx=lambda y:X0+(y-2000)/25*(X1-X0); fy=lambda v:T+(42-v)/54*(B-T); Y=range(2000,2026)
    for v in(40,30,20,10,-10): c.rect(X0,fy(v)-1.5,X1,fy(v)+1.5,LINE); c.t(MX,fy(v)+26,f'{v:+d}%',72,400,MUTED)
    c.t(MX,fy(0)+26,'2000',72,700,INK2); c.rect(X0,fy(0)-3,X1,fy(0)+3,INK2); c.line([(fx(2019),T),(fx(2019),B)],GREY,4)
    for k,col in(('USA',INK),('ITA',ACC)):
        c.line([(fx(y),fy(G0(k,y))) for y in Y],col,24)
        for y in(2019,2025): c.dot(fx(y),fy(G0(k,y)),32,col)
    c.dot(fx(2000),fy(0),32,INK)
    c.t(fx(2019)-50,fy(G0('USA',2019))-50,sg(G0('USA',2019)),190,650,INK,True,a='rs',halo=12)
    c.t(fx(2019)-50,fy(0)-50,sg(G0('ITA',2019)),190,650,ACCT,True,a='rs',halo=12)
    for k,n,col in(('USA','America',INK),('ITA','Italy',ACCT)):
        y=fy(G0(k,2025)); c.t(X1+50,y+50,sg(G0(k,2025)),190,650,col,True); c.t(X1+50,y+165,n,104,700,col)
    for y in(2000,2005,2010,2015,2019,2025): c.t(fx(y),B+100,str(y),80,600 if y in(2000,2019,2025) else 400,INK if y in(2000,2019,2025) else MUTED,a='ms')
    c.foot(SRC()); c.save('SPARE_1.png')
def spare2():
    c=Card(3600); c.head('Output per person, 2001 to 2025',['Italy was no richer per person','in 2019 than in 2000'],['Each bar: one year against the year 2000, after inflation'])
    X0,X1,q=MX,WD-MX,29; st=(X1-X0)/25; ZA,ZI=2230,2760
    for k,n,z,hi,lo in(('USA','America',ZA,INK,GREY),('ITA','Italy',ZI,ACCT,'#e0a994')):
        c.t(X0,z-(14 if k=='USA' else 9)*q,n,130,700,hi)
        for y in range(2001,2026):
            v=G0(k,y); x=X0+(y-2001)*st; c.rect(x+9,z,x+st-9,z-v*q,hi if y in(2019,2025) else lo)
        c.rect(X0,z-3,X1,z+3,INK2)
        for y in(2019,2025):
            v=G0(k,y); c.t(X0+(y-2000)*st-9,z-max(v,0)*q-35,sg(v),130,700,hi,a='rs',halo=12)
    for y in(2001,2005,2010,2015,2019,2025): c.t(X0+(y-2000.5)*st,3160,str(y),80,600 if y in(2019,2025) else 400,INK if y in(2019,2025) else MUTED,a='ms')
    c.foot(SRC()); c.save('SPARE_2.png')
def draw(n): globals()[n]()
