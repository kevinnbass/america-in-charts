"""2_cards.py [--check]
From ../tables/months_by_state.tsv: writes ../tables/years.tsv, ../tables/states.tsv, ../tables/months.tsv and the three pictures ../card_*.png.
--check writes nothing: it computes the tables again, compares them with the saved ones, and tests every number printed on the pictures and in the text.
A year is the average of January to September and November: there is no file for October 2025, and December 2026 isn't out."""
import os,sys
from collections import defaultdict
H=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(H,'..','tables'); P=os.path.join(H,'..')
MONTHS=[1,2,3,4,5,6,7,8,9,11]
ST=dict(p.split('=') for p in '1=AL 2=AK 4=AZ 5=AR 6=CA 8=CO 9=CT 10=DE 11=DC 12=FL 13=GA 15=HI 16=ID 17=IL 18=IN 19=IA 20=KS 21=KY 22=LA 23=ME 24=MD 25=MA 26=MI 27=MN 28=MS 29=MO 30=MT 31=NE 32=NV 33=NH 34=NJ 35=NM 36=NY 37=NC 38=ND 39=OH 40=OK 41=OR 42=PA 44=RI 45=SC 46=SD 47=TN 48=TX 49=UT 50=VT 51=VA 53=WA 54=WV 55=WI 56=WY'.split())
def load():
    M=defaultdict(lambda:[0,0,0,0]); S=defaultdict(lambda:[0,0])
    for l in open(os.path.join(T,'months_by_state.tsv')).read().split('\n')[1:]:
        if not l: continue
        t,s,*v=l.split('\t'); v=[int(x) for x in v]; y,m=map(int,t.split('-'))
        for i in range(4): M[t][i]+=v[i]
        if m in MONTHS: S[y,ST[s]][0]+=v[0]/len(MONTHS); S[y,ST[s]][1]+=v[2]/len(MONTHS)
    Y={y:[sum(M[f'{y}-{m:02d}'][i] for m in MONTHS)/len(MONTHS) for i in range(4)] for y in range(1994,2027)}
    return M,S,Y
sh=lambda n,f:100*f/(n+f)
M,S,Y=load(); YS={y:sh(v[0],v[2]) for y,v in Y.items()}; SS={k:sh(*v) for k,v in S.items()}
def tables():
    a=['year\tnative_born_employed\tforeign_born_employed\tforeign_born_share_of_workers_pct\tshare_of_native_born_with_a_job_pct\tshare_of_foreign_born_with_a_job_pct']
    a+=['%d\t%.0f\t%.0f\t%.2f\t%.1f\t%.1f'%(y,v[0],v[2],YS[y],100*v[0]/(v[0]+v[1]),100*v[2]/(v[2]+v[3])) for y,v in sorted(Y.items())]
    b=['state\tshare_1994_pct\tshare_2026_pct\tnative_1994\tforeign_1994\tnative_2026\tforeign_2026']
    b+=['%s\t%.1f\t%.1f\t%.0f\t%.0f\t%.0f\t%.0f'%(s,SS[1994,s],SS[2026,s],*S[1994,s],*S[2026,s]) for s in sorted(ST.values(),key=lambda s:-SS[2026,s])]
    c=['month\tnative_born_employed\tforeign_born_employed\tforeign_born_share_of_workers_pct']+['%s\t%.0f\t%.0f\t%.2f'%(t,v[0],v[2],sh(v[0],v[2])) for t,v in sorted(M.items())]
    return {'years.tsv':a,'states.tsv':b,'months.tsv':c}
over=lambda y:{s for s in ST.values() if SS[y,s]>=20}
def check():
    ok=True
    def t(n,c):
        nonlocal ok; ok&=bool(c); print('ok   ' if c else 'FAULT',n)
    for n,r in tables().items(): t('table '+n,open(os.path.join(T,n)).read()=='\n'.join(r)+'\n')
    t('9.6% in 1994',f'{YS[1994]:.1f}'=='9.6'); t('19.2% in 2026',f'{YS[2026]:.1f}'=='19.2'); t('16.1% in 2012',f'{YS[2012]:.1f}'=='16.1')
    t('12 million, then 31 million',round(Y[1994][2]/1e6)==12 and round(Y[2026][2]/1e6)==31); t('123 million workers, then 163 million',[round((Y[y][0]+Y[y][2])/1e6) for y in (1994,2026)]==[123,163])
    t('about two thirds of the rise by 2012, and by 2011',all(.63<(YS[y]-YS[1994])/(YS[2026]-YS[1994])<.70 for y in (2011,2012)))
    t('up in 50 states and D.C.',all(SS[2026,s]>SS[1994,s] for s in ST.values()) and len(ST)==51)
    t('over 1 in 5 in 1994: California alone',over(1994)=={'CA'}); t('ten states in 2026',over(2026)==set('CA NJ FL NY MD TX MA WA NV HI'.split()))
    t('Maryland 1 in 14, then 1 in 4',round(100/SS[1994,'MD'])==14 and round(100/SS[2026,'MD'])==4); t('New Jersey 1 in 6, then 1 in 3',round(100/SS[1994,'NJ'])==6 and round(100/SS[2026,'NJ'])==3)
    t('BLS printed for 2010: 21,969 foreign born and 117,095 native born, thousands',[round(sum(M[f'2010-{m:02d}'][i] for m in range(1,13))/12e3) for i in (2,0)]==[21969,117095])
    return ok
PAPER,INK,INK2,MUTED,LINE,PANEL,ACC,ACCT='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#eeebe2','#c96442','#9a3e20'
W=3000; L=135; R=W-135
def draw_all():
    from PIL import Image,ImageDraw,ImageFont
    def font(serif,size,wt):
        f=ImageFont.truetype(os.path.join(H,'fonts','newsreader.woff2' if serif else 'inter.woff2'),size); f.set_variation_by_axes([wt,72] if serif else [32,wt]); return f
    class Card:
        def __init__(s,h,title,sub):
            s.im=Image.new('RGB',(W,h),PAPER); s.d=ImageDraw.Draw(s.im); s.h=h
            x=L
            for ch in 'WHO DOES AMERICA\u2019S WORK, 1994 TO 2026': s.d.text((x,110),ch,font=font(0,74,600),fill=MUTED); x+=s.d.textlength(ch,font=font(0,74,600))+9
            s.d.rectangle((L,235,R,238),fill=LINE); y=290
            z=next(z for z in range(205,150,-1) if all(s.d.textlength(t,font=font(1,z,650))<=R-L for t in title))
            for t in title: s.d.text((L,y),t,font=font(1,z,650),fill=INK); y+=int(z*1.05)
            y+=40
            for t in sub: s.t((L,y),t,88,450,INK2); y+=116
            s.y=y
        def t(s,p,t,size,wt=400,fill=INK,a='la',serif=0):
            assert size>=70; f=font(serif,size,wt); b=s.d.textbbox(p,t,font=f,anchor=a); assert b[0]>=L-12 and b[2]<=R+12 and b[3]<s.h-40,(t,b); s.d.text(p,t,font=f,fill=fill,anchor=a)
        def foot(s,bold,src):
            y=s.h-110-88*len(src)-(110 if bold else 0); s.d.rectangle((L,y-45,R,y-42),fill=LINE)
            if bold: s.t((L,y),bold,78,650,INK2); y+=110
            for l in src: s.t((L,y),l,70,400,MUTED); y+=88
        def save(s,n): assert s.h<=1.25*W; s.im.save(os.path.join(P,n),optimize=True); print(n,s.im.size)
    SRC=['Source: Census Bureau and BLS, Current Population Survey, people 16 and older with a','job. Average of January to September and November of each year.']
    # 1. every year
    c=Card(3300,['1994: 1 in 10 workers','born abroad. Now: 1 in 5.'],['Share of all employed people in America who were born abroad']); d=c.d
    base=c.h-520; top=c.y+130; k=(base-top)/21.5; x0=L+400; gap=16; w=(R-x0-32*gap)/33
    for i,y in enumerate(range(1994,2027)):
        x=x0+i*(w+gap); f=ACC if y in(1994,2026) else '#b9b3a5'; d.rectangle((x,base-k*YS[y],x+w,base),fill=f)
        if (y-1994)%4==0: c.t((x if y==1994 else x+w if y==2026 else x+w/2,base+28),str(y),74,600,INK2,'la' if y==1994 else 'ra' if y==2026 else 'ma')
    d.rectangle((L,base,R,base+4),fill=INK)
    for v,s in ((20,'1 in 5'),(10,'1 in 10')):
        yy=base-k*v
        for x in range(x0,R,46): d.rectangle((x,yy-2,x+24,yy+2),fill=INK2)
        c.t((L,yy),s,104,700,INK,'lm')
    c.t((R,base-k*20-26),f'{YS[2026]:.1f}%',150,700,ACCT,'rs')
    c.t((x0,base-k*11.7),f'{YS[1994]:.1f}%',122,700,ACCT,'ls')
    c.foot(None,SRC); c.save('card_1_every_year.png')
    # 2. the states
    G='AK 0 0;ME 10 0;VT 9 1;NH 10 1;WA 0 2;ID 1 2;MT 2 2;ND 3 2;MN 4 2;IL 5 2;WI 6 2;MI 7 2;NY 8 2;RI 9 2;MA 10 2;OR 0 3;NV 1 3;WY 2 3;SD 3 3;IA 4 3;IN 5 3;OH 6 3;PA 7 3;NJ 8 3;CT 9 3;CA 0 4;UT 1 4;CO 2 4;NE 3 4;MO 4 4;KY 5 4;WV 6 4;VA 7 4;MD 8 4;DE 9 4;AZ 1 5;NM 2 5;KS 3 5;AR 4 5;TN 5 5;NC 6 5;SC 7 5;DC 8 5;OK 3 6;LA 4 6;MS 5 6;AL 6 6;GA 7 6;HI 0 7;TX 3 7;FL 8 7'
    c=Card(3640,['1 in 5 workers born abroad:','California in 1994. Ten states now.'],['Foreign-born share of workers, 1994 and 2026, in percent.']); d=c.d
    kx=L; ky=c.y+22; d.rectangle((kx,ky,kx+62,ky+62),fill=ACC); c.t((kx+88,ky+31),'at least 1 in 5 now',78,600,INK2,'lm')
    kx+=1000; d.rectangle((kx,ky,kx+62,ky+62),fill='#e1dcd0'); c.t((kx+88,ky+31),'below 1 in 5',78,600,INK2,'lm')
    g=12; tw=(R-L-10*g)/11; oy=ky+130; th=248
    pos={q.split()[0]:tuple(map(int,q.split()[1:])) for q in G.split(';')}; assert set(pos)==set(ST.values()) and len(set(pos.values()))==51
    for s,(cx,cy) in pos.items():
        x=L+cx*(tw+g); y=oy+cy*(th+g); hot=SS[2026,s]>=20; d.rectangle((x,y,x+tw,y+th),fill=ACC if hot else '#e1dcd0'); ink='#ffffff' if hot else INK
        c.t((x+tw/2,y+66),s,92,700,ink,'mm'); c.t((x+tw/2,y+174),f'{SS[1994,s]:.0f}\u2192{SS[2026,s]:.0f}',70,500,ink,'mm')
    c.foot('Up in all 50 states and D.C.',SRC); c.save('card_2_states.png')
    # 3. every worker, one square = 500,000
    c=Card(3500,['12 million foreign-born workers','in 1994. 31 million now.'],['Everybody with a job in America. One square is 500,000 people.']); d=c.d
    cols=16; q=66; g=13; gw=cols*(q+g)-g; base=c.h-700
    for y,x0 in ((1994,L),(2026,R-gw)):
        nf=round(Y[y][2]/500e3); n=round((Y[y][0]+Y[y][2])/500e3)
        for i in range(n):
            r,k_=divmod(i,cols); x=x0+k_*(q+g); yy=base-r*(q+g)-q; d.rectangle((x,yy,x+q,yy+q),fill=ACC if i<nf else '#cfc9bb')
        rows=-(-n//cols); c.t((x0,base-rows*(q+g)-30),str(y),150,700,INK,'ls',1)
        c.t((x0,base+40),f'{Y[y][2]/1e6:.0f} of {(Y[y][0]+Y[y][2])/1e6:.0f} million',118,700,ACCT); c.t((x0,base+185),f'{YS[y]:.1f}% born abroad',92,600,INK2)
    c.foot(None,SRC); c.save('card_3_every_worker.png')
if __name__=='__main__':
    if '--check' in sys.argv: sys.exit(0 if check() else 1)
    for n,r in tables().items(): open(os.path.join(T,n),'w').write('\n'.join(r)+'\n')
    draw_all(); sys.exit(0 if check() else 1)
