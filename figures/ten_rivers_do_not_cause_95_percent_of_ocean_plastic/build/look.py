"""Look of the cards: LOOK.md of Dec. 18, 2026. All colours and type in one place."""
import os
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__))
PAPER,INK,INK2,MUTED,LINE,SOFT,ACC,ACCT='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#eeebe2','#c96442','#9a3e20'
W,M=3000,135
def serif(s,w=650):
    f=ImageFont.truetype(H+'/fonts/newsreader.woff2',s); ax=f.get_variation_axes(); v=[]
    for a in ax:
        n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']; v.append(w if 'eight' in n else min(72,a['maximum']))
    f.set_variation_by_axes(v); return f
def sans(s,w=400):
    f=ImageFont.truetype(H+'/fonts/inter.woff2',s); v=[]
    for a in f.get_variation_axes():
        n=a['name'].decode() if isinstance(a['name'],bytes) else a['name']; v.append(w if 'eight' in n else min(32,a['maximum']))
    f.set_variation_by_axes(v); return f
class Card:
    def __init__(s,h): s.im=Image.new('RGB',(W,h),PAPER); s.d=ImageDraw.Draw(s.im); s.h=h; s.y=120
    def w(s,t,f): return s.d.textlength(t,font=f)
    def wrap(s,t,f,mx):
        o=[];c=''
        for x in t.split():
            n=(c+' '+x).strip()
            if s.w(n,f)>mx and c: o.append(c); c=x
            else: c=n
        return o+[c]
    def text(s,x,y,t,f,c=INK,a='ls'):
        l=s.d.textbbox((x,y),t,font=f,anchor=a)
        assert l[0]>=0 and l[2]<=W and l[3]<=s.h, ('cut off',t,l)
        s.d.text((x,y),t,font=f,fill=c,anchor=a)
    def para(s,t,f,c=INK,mx=None,lh=1.25,x=M):
        for l in s.wrap(t,f,mx or W-2*M): s.y+=int(f.size*lh); s.text(x,s.y,l,f,c)
    def rule(s,gap=45): s.y+=gap; s.d.rectangle((M,s.y,W-M,s.y+3),fill=LINE); s.y+=3
    def kicker(s,t):
        f=sans(72,600); x=M; s.y+=60
        for ch in t.upper(): s.text(x,s.y,ch,f,MUTED); x+=s.w(ch,f)+9
        s.rule(40)
    def claim(s,who,quote,verdict,vc=ACCT):
        f=sans(78,400); q=serif(118,560); v=sans(96,700); vw=s.w(verdict,v)
        s.y+=105; s.text(M,s.y,who,f,MUTED); s.text(W-M,s.y,verdict,v,vc,'rs')
        s.y+=12; s.para(quote,q,INK,W-2*M,1.13); s.rule(48)
    def save(s,p): s.im.save(p,optimize=True)
