"""python3 draw_cards.py [OUTDIR]   draws the three cards from the saved sources (Pillow with woff2 support)."""
import os,sys
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.dont_write_bytecode=True
import make_tables as M
PAPER,INK,INK2,MUTED,LINE,PANEL,ACC,ACCT='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#eeebe2','#c96442','#9a3e20'
W,MX,SS=3000,140,2
SP=M.spending(); R={a:M.ltt('reading',a) for a in(9,13,17)}
def font(sz,w=400,serif=False):
    f=ImageFont.truetype(os.path.join(H,'fonts','newsreader.woff2' if serif else 'inter.woff2'),int(sz*SS))
    ax=f.get_variation_axes(); v=[]
    for a in ax:
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(w if 'eight' in n else min(a['maximum'],max(a['minimum'],sz/4)))
    f.set_variation_by_axes(v); return f
class Card:
    def __init__(s,h): s.h=h; s.im=Image.new('RGB',(W*SS,h*SS),PAPER); s.d=ImageDraw.Draw(s.im)
    def t(s,x,y,txt,sz,w=400,c=INK,serif=False,a='ls',halo=0):
        f=font(sz,w,serif); wd=f.getlength(txt)/SS
        l=x-(wd if a[0]=='r' else wd/2 if a[0]=='m' else 0); assert l>=MX-70 and l+wd<=W-60,(txt,l,l+wd); assert y<=s.h-30
        s.d.text((x*SS,y*SS),txt,font=f,fill=c,anchor=a,stroke_width=halo*SS,stroke_fill=PAPER); return wd
    def rect(s,x0,y0,x1,y1,c,r=0): s.d.rounded_rectangle([x0*SS,y0*SS,x1*SS,y1*SS],r*SS,fill=c)
    def line(s,pts,c,w): s.d.line([(x*SS,y*SS) for x,y in pts],fill=c,width=int(w*SS),joint='curve')
    def dot(s,x,y,r,c,ring=8):
        s.d.ellipse([(x-r-ring)*SS,(y-r-ring)*SS,(x+r+ring)*SS,(y+r+ring)*SS],fill=PAPER); s.d.ellipse([(x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS],fill=c)
    def head(s,kick,title,sub):
        x=MX
        for ch in kick.upper(): x+=s.t(x,170,ch,70,600,MUTED)+7
        s.rect(MX,212,W-MX,216,LINE); y=400
        z=196
        while max(font(z,650,True).getlength(l) for l in title)/SS>W-2*MX: z-=2
        for l in title: s.t(MX,y,l,z,650,INK,True); y+=206
        y-=70
        z=84
        while max(font(z).getlength(l) for l in sub)/SS>W-2*MX: z-=1
        assert z>=70
        for l in sub: s.t(MX,y,l,z,400,INK2); y+=108
        return y
    def foot(s,text):
        f=font(70); lines=['']
        for w in text.split():
            q=(lines[-1]+' '+w).strip(); lines=lines[:-1]+[q] if f.getlength(q)/SS<=W-2*MX else lines+[w]
        y=s.h-70-94*(len(lines)-1); s.rect(MX,y-112,W-MX,y-108,LINE)
        for l in lines: s.t(MX,y,l,70,400,MUTED); y+=94
    def save(s,f): s.im.resize((W,s.h),Image.LANCZOS).save(f,optimize=True); print(f,W,s.h,round(s.h/W,3))
usd=lambda v:f'${v:,.0f}'
TITLE1=['Spending per pupil: up 160%.','Reading at 13: up one point.']
TITLE2=['$10,800 more per pupil a year.','13-year-olds read no better.']
TITLE3=['Each pupil costs 2.6 times as much.','13-year-olds read the same.']
SRC='Source: NCES, Digest of Education Statistics 2025, table 236.55 (current spending, 2024-25 dollars); NAEP long-term trend, reading, scale 0 to 500.'
def card1(out):
    c=Card(3500); c.head('U.S. schools, 1971 to 2025',TITLE1,['Every school year since the national reading test began'])
    X0,X1=MX+10,W-MX; step=(X1-X0)/55; cx=lambda y:X0+(y-1971+.5)*step
    # reading panel, 200 to 300
    T,B=1010,1560; fy=lambda v:B-(v-200)/100*(B-T)
    c.t(MX,900,'Average reading score of 13-year-olds',84,700)
    for v in(200,250,300): c.rect(X0,fy(v)-1.5,X1,fy(v)+1.5,LINE)
    c.t(X0,fy(300)-18,'300',70,400,MUTED); c.t(X0,fy(200)-18,'200',70,400,MUTED)
    ys=sorted(R[13]); c.line([(cx(y),fy(R[13][y])) for y in ys],ACC,12)
    for y in ys: c.dot(cx(y),fy(R[13][y]),20,ACC)
    c.t(cx(1971)-20,fy(255)-62,'255',150,650,INK,True); c.t(cx(2025)+20,fy(256)-62,'256',150,650,ACCT,True,'rs'); c.t(cx(2012),fy(263)-50,'263 in 2012',72,400,MUTED,a='ms'); c.t(cx(1971)-20,fy(255)+105,'1971',72,400,MUTED); c.t(cx(2025)+20,fy(255)+105,'2025',72,400,MUTED,a='rs')
    # money panel
    T2,B2=1960,3090; top=20000; gy=lambda v:B2-v/top*(B2-T2)
    c.t(MX,1770,'Public school spending per pupil, after inflation',84,700)
    for y in range(1971,2024):
        v=SP[y][1]; c.rect(cx(y)-step*.36,gy(v),cx(y)+step*.36,B2,ACC if y==2023 else INK2 if y==1971 else '#a9a498',5)
    c.rect(X0,B2,X1,B2+4,INK2)
    c.rect(cx(1971)-3,gy(9100),cx(1971)+3,gy(SP[1971][1]),INK2); c.t(cx(1971)-20,gy(9100)-25,usd(SP[1971][1]),150,650,INK,True); c.t(cx(2023)+step*.4,gy(SP[2023][1])-40,usd(SP[2023][1]),150,650,ACCT,True,'rs')
    for y in(1971,1980,1990,2000,2010,2023): c.t(cx(y)+(0 if y!=1971 else -20),B2+96,str(y),72,400,MUTED,a='ls' if y==1971 else 'ms')
    c.foot(SRC); c.save(os.path.join(out,'PICTURE_1_two_panels.png'))
def card2(out):
    c=Card(3500); c.head('U.S. schools, 1971 to 2023',TITLE2,['Each dot is a national test. Right: more money. Up: better reading.'])
    X0,X1,T,B=MX+150,W-MX-20,1010,2950; fx=lambda v:X0+(v-6000)/12900*(X1-X0); fy=lambda v:B-(v-188)/116*(B-T)
    for v in(200,220,240,260,280,300): c.rect(X0,fy(v)-1.5,X1,fy(v)+1.5,LINE); c.t(X0-30,fy(v)+25,str(v),72,400,MUTED,a='rs')
    c.t(MX,930,'Reading score (line: the 1971 level)',72,600,MUTED)
    for a,col,name in((17,'#8f8a7e','17-year-olds'),(13,ACC,'13-year-olds'),(9,'#8f8a7e','9-year-olds')):
        ys=[y for y in sorted(R[a]) if y in SP]; pts=[(fx(SP[y][1]),fy(R[a][y])) for y in ys]; big=a==13
        c.rect(pts[0][0],pts[0][1]-(4 if big else 2.5),max(q[0] for q in pts),pts[0][1]+(4 if big else 2.5),'#e3ab94' if big else '#c9c3b5')
        for q in pts: c.dot(*q,27 if big else 20,col)
        k=INK if big else INK2; sz=140 if big else 100; x,y=pts[0]; x-=27
        w=c.t(x,y+(150 if big else 125),f'{R[a][ys[0]]:.0f}',sz,650,k,True,halo=12); c.t(x+w+24,y+(150 if big else 125),f'in {ys[0]}',72,400,MUTED,halo=12)
        c.t(x,y+(250 if big else 220),name,80,700,ACCT if big else INK2,halo=12)
        x,y=pts[-1]; x+=27; dy=-75 if a==17 else (165 if big else 250)
        w=c.t(x,y+dy,f'in {ys[-1]}',72,400,MUTED,a='rs'); c.t(x-w-24,y+dy,f'{R[a][ys[-1]]:.0f}',sz,650,ACCT if big else k,True,'rs')
    c.rect(X0,B,X1,B+4,INK2)
    for v in(8000,10000,12000,14000,16000,18000): c.t(fx(v),B+90,usd(v),72,400,MUTED,a='ms')
    c.t(MX,B+195,'Spending per pupil in the school year of the test, in 2024-25 dollars',72,600,MUTED)
    c.foot(SRC); c.save(os.path.join(out,'PICTURE_2_every_test_a_dot.png'))
def card3(out):
    ys=sorted(R[13]); c=Card(3740); y0=c.head('U.S. schools, 1971 to 2025',TITLE3,['Sixteen national reading tests, all on one scale'])
    c.t(MX,930,'Year',72,600,MUTED); c.t(MX+330,930,'Spending per pupil, after inflation',72,600,MUTED); c.t(W-MX,930,'Reading at 13',72,600,MUTED,a='rs'); c.rect(MX,966,W-MX,970,LINE)
    rh=(3445-985)/16; X0=MX+330; full=1500
    for i,y in enumerate(ys):
        t=985+i*rh; m=t+rh/2; e=y in(1971,2025); k=(1971,2023,2025)
        c.t(MX,m+30,str(y),84,700 if y in k else 400,INK if y in k else INK2)
        if y in SP:
            v=SP[y][1]; L=v/17553*full; c.rect(X0,m-42,X0+L,m+42,ACC if y==2023 else INK2 if y==1971 else '#bdb8ab',6); c.t(X0+L+28,m+28,usd(v),78,700 if y in k else 400,INK if y in k else INK2)
        else: c.t(X0,m+28,'spending not yet published',72,400,MUTED)
        c.t(W-MX,m+40,f'{R[13][y]:.0f}',124,650,ACCT if y==2025 else INK,True,'rs')
        if i<15: c.rect(MX,t+rh-1.5,W-MX,t+rh+1.5,LINE)
    c.foot(SRC); c.save(os.path.join(out,'PICTURE_3_sixteen_tests.png'))
if __name__=='__main__':
    o=sys.argv[1] if len(sys.argv)>1 else os.path.join(H,'..'); 
    for f in(card1,card2,card3): f(o)
