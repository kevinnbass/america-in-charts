"""Draws the card from the saved files, by way of counts.py. Needs Pillow."""
import sys
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H))
from PIL import Image,ImageDraw,ImageFont
import counts as M
OUT=H.parent/'out'; FD=str(H/'fonts')+'/'
PAPER,INK,INK2,MUTE,LINE,ACC,ACCT='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20'; GREY='#c9c3b5'
def font(sz,w=400,serif=False):
    f=ImageFont.truetype(FD+('newsreader.woff2' if serif else 'inter.woff2'),sz); ax=f.get_variation_axes()
    v=[]
    for a in ax:
        n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']
        v.append(w if 'eight' in n else min(a['maximum'],max(a['minimum'],sz/4)))
    f.set_variation_by_axes(v); return f
W=3000;X0=135
class Card:
    def __init__(s,h,kick,title,sub):
        s.S=2; s.h=h; s.im=Image.new('RGB',(W*2,h*2),PAPER); s.d=ImageDraw.Draw(s.im)
        s.t(X0,100,kick,58,600,MUTE,sp=5); s.line([(X0,200),(W-X0,200)],LINE,4)
        y=240
        for l in title: s.t(X0,y,l,172,650,INK,serif=True); y+=184
        y+=30
        for l in sub: s.t(X0,y,l,76,400,INK2); y+=100
        s.y=y
    def w(s,t,sz,w=400,serif=False): return font(sz*2,w,serif).getlength(t)/2
    def t(s,x,y,t,sz,w=400,c=INK,a='la',serif=False,sp=0,halo=False):
        f=font(sz*2,w,serif)
        if sp:
            for ch in t: s.d.text((x*2,y*2),ch,font=f,fill=c,anchor=a); x+=f.getlength(ch)/2+sp
        else: s.d.text((x*2,y*2),t,font=f,fill=c,anchor=a,**(dict(stroke_width=14,stroke_fill=PAPER) if halo else {}))
    def line(s,p,c,w): s.d.line([(x*2,y*2) for x,y in p],fill=c,width=int(w*2),joint='curve')
    def dot(s,x,y,r,c):
        s.d.ellipse([(x-r-5)*2,(y-r-5)*2,(x+r+5)*2,(y+r+5)*2],fill=PAPER); s.d.ellipse([(x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2],fill=c)
    def foot(s,b,src):
        s.fits(src); y=s.h-90-78*len(src)
        for l in src: s.t(X0,y,l,58,400,MUTE); y+=78
        y=s.h-90-78*len(src)-110*len(b)-20
        s.line([(X0,y-40),(W-X0,y-40)],LINE,4)
        for l in b: s.t(X0,y,l,84,650,INK); y+=110
    def fits(s,ls): assert all(s.w(l,58)<=W-2*X0 for l in ls),[(round(s.w(l,58)),l) for l in ls]
    def save(s,n): s.im.resize((W,s.h),Image.LANCZOS).save(n,optimize=True)
def clip(p,y0):
    """cut a path at the lower edge of the plot"""
    o=[];
    for a,b in zip(p,p[1:]):
        ia,ib=a[1]>=y0,b[1]>=y0
        if ia and not o: o=[[a]]
        if ia!=ib:
            k=(y0-a[1])/(b[1]-a[1]); m=(a[0]+k*(b[0]-a[0]),y0)
            if ib: o.append([m,b])
            else: o[-1].append(m)
        elif ia: o[-1].append(b)
    return o
def path(c): return [(s,l) for y,s,l in M.path(c)]
def label(c): return f"{M.life(c):.1f} years, ${M.spend(c):,.0f}"
def card(to):
    k=Card(3578,f'{len(M.BOTH)} COUNTRIES, 1970 TO 2024',['Costa Rica outlives America','on a seventh of the money'],['Each line is one country moving through the years.','The dot is 2024.'])
    top,bot,l,r=k.y+110,2775,X0+150,W-X0-60; xm,y0,y1=15500,70,87
    X=lambda v:l+(r-l)*v/xm; Y=lambda v:bot-(bot-top)*(v-y0)/(y1-y0)
    k.t(X0,top-95,'Life expectancy at birth, years',66,600,INK2)
    for v in (70,75,80,85): k.line([(l,Y(v)),(r,Y(v))],LINE,4); k.t(l-30,Y(v),str(v),66,400,MUTE,'rm')
    for v in (0,5000,10000,15000): k.t(X(v),bot+30,f'${v:,}',66,400,MUTE,'ma' if v else 'la')
    k.t(r,bot+115,'Health spending per person, per year',66,600,INK2,'ra')
    for c in M.OTHERS:
        if c not in('CRI','FRA'):
            for s in clip(path(c),y0): k.line([(X(a),Y(b)) for a,b in s],GREY,5)
    for c in M.OTHERS: 
        if c not in('CRI','FRA'): a,b=path(c)[-1]; k.dot(X(a),Y(b),11,MUTE)
    for c,w,col in (('FRA',9,INK),('CRI',12,INK),('USA',18,ACC)):
        for s in clip(path(c),y0): k.line([(X(a),Y(b)) for a,b in s],col,w)
        a,b=path(c)[-1]; k.dot(X(a),Y(b),26 if c=='USA' else 21,col)
    a,b=path('USA')[-1]; k.t(X(a)+45,Y(b)-255,'America',104,700,ACCT,'ra',halo=True); k.t(X(a)+45,Y(b)-135,label('USA'),74,600,INK,'ra',halo=True)
    a,b=path('CRI')[-1]; q=(X(120),Y(86.7)); k.line([(X(a),Y(b)-28),(X(a)-60,q[1]+225)],INK,5); k.t(q[0],q[1],'Costa Rica',104,700,INK,halo=True); k.t(q[0],q[1]+120,label('CRI'),74,600,INK,halo=True)
    a,b=path('FRA')[-1]; k.line([(X(a)+20,Y(b)-20),(X(8700),Y(86.0))],INK,5); k.t(X(8760),Y(86.75),'France',84,700,INK,halo=True); k.t(X(8760),Y(86.75)+98,label('FRA'),74,600,INK,halo=True)
    a,b=min(((x,y) for x,y in path('USA') if 12000<x<13000),key=lambda p:p[1]); k.t(X(a),Y(b)+25,'COVID',62,400,MUTE,'ma')
    k.foot([f'{len(M.longer())} of the {len(M.OTHERS)} other countries live longer than America.','Every one of them pays less.'],["Source: OECD, all countries in its tables with both numbers for 2024, a few of them estimated or","provisional. Each year's dollars, evened out for local prices. Lines start with a country's first numbers,",f"Costa Rica's in {M.path('CRI')[0][0]}. The World Bank shows a COVID dip there, too. Lines under 70 are cut."])
    k.save(to)
if __name__=='__main__': card(sys.argv[1] if len(sys.argv)>1 else OUT/'CARD.png')
