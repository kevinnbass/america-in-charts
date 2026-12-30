"""make.py : tables and the card out of proof/sources.  make.py --check : counts every number of text and card again by a second way, and two controls that must fail."""
import json,sys,csv,os
H=os.path.dirname(os.path.abspath(__file__)); S=H+'/sources/'; T=H+'/tables/'; OUT=H+'/../out/'
EU='AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE'.split()
EUN='Austria,Belgium,Bulgaria,Croatia,Cyprus,Czechia,Denmark,Estonia,Finland,France,Germany,Greece,Hungary,Ireland,Italy,Latvia,Lithuania,Luxembourg,Malta,Netherlands,Poland,Portugal,Romania,Slovakia,Slovenia,Spain,Sweden'.split(',')
def wb(f):
    d={}
    for x in json.load(open(S+f))[1]:
        if x['value'] is not None: d.setdefault(x['countryiso3code'],{})[int(x['date'])]=x['value']
    return d
GCB={'Territorial Emissions':'gcb2026_territorial_emissions.tsv','Consumption Emissions':'gcb2026_consumption_emissions.tsv'}
def gcb(sheet):
    head=None; d={}
    for l in open(S+GCB[sheet],encoding='utf-8'):
        r=l.rstrip('\n').split('\t')
        if 'China' in r: head=r
        elif head and r[0].strip().isdigit():
            for n,v in zip(head[1:],r[1:]):
                if n and v: d.setdefault(n.strip(),{})[int(r[0])]=float(v)*3.664      # tons of carbon into tons of CO2, the sheet's own factor
    return d
c=wb('wb_co2_all.json'); CH=c['CHN']; US=c['USA']; EE=c['EUU']; Y=list(range(1970,2025)); BO={y:US[y]+EE[y] for y in Y}
b=gcb('Consumption Emissions'); usn=[k for k in b if k in('USA','United States','United States of America')][0]
YB=[y for y in sorted(b['China']) if all(y in b[k] for k in EUN) and y in b[usn]]
BB={y:b[usn][y]+sum(b[k][y] for k in EUN) for y in YB}; BC={y:b['China'][y] for y in YB}
def tables():
    with open(T+'co2_1970_2024.tsv','w') as f:
        f.write('year\tchina_mt\tusa_mt\teu27_mt\tusa_plus_eu27_mt\n'); [f.write(f'{y}\t{CH[y]}\t{US[y]}\t{EE[y]}\t{BO[y]:.4f}\n') for y in Y]
    with open(T+'co2_by_buyer.tsv','w') as f:
        f.write('year\tchina_mt\tusa_plus_eu27_mt\n'); [f.write(f'{y}\t{BC[y]:.1f}\t{BB[y]:.1f}\n') for y in YB]
def check():
    bad=[]
    def t(n,ok,v): print('ok ' if ok else 'BAD',n,v); ok or bad.append(n)
    t('China above both, 2024',CH[2024]>BO[2024],(CH[2024],BO[2024]))
    t('above in every year from 2010, below in every year before',all((CH[y]>BO[y])==(y>=2010) for y in Y),'')
    t('a quarter since 2000',.245<1-BO[2024]/BO[2000]<.255,1-BO[2024]/BO[2000])
    r=(CH[2024]-CH[2000])/(BO[2000]-BO[2024]); t('more than three for each ton',r>3,r)
    t('card numbers',[round(x/1000,1) for x in(CH[2000],CH[2024],BO[2000],BO[2024],CH[2024]-CH[2000],BO[2000]-BO[2024])]==[3.6,13.1,9.5,7.1,9.5,2.4],'')
    s=sum(c[k][2024] for k in EU); t('EU = sum of its 27',abs(s-EE[2024])<.5,(s,EE[2024]))
    pc=wb('wb_co2_pc_all.json'); print('    per head 2024',[pc[k][2024] for k in('CHN','USA','EUU')])
    more=[k for k in 'GBR NOR CHE ISL ALB BIH MKD UKR BLR MDA'.split()]; f=lambda y:BO[y]+sum(c[k][y] for k in more)
    t('Europe wider (UK, Norway, Ukraine ...)',CH[2024]>f(2024) and (CH[2024]-CH[2000])/(f(2000)-f(2024))>3 and .24<1-f(2024)/f(2000)<.29,(f(2024),(CH[2024]-CH[2000])/(f(2000)-f(2024)),1-f(2024)/f(2000)))
    # second source: Global Carbon Budget, own sums out of the workbook
    g=gcb('Territorial Emissions'); G={y:g[usn][y]+sum(g[k][y] for k in EUN) for y in(2000,2024,2025)}; C=g['China']
    for y in(2024,2025): t(f'second source {y}',C[y]>G[y] and (C[y]-C[2000])/(G[2000]-G[y])>3,(round(C[y]),round(G[y]),(C[y]-C[2000])/(G[2000]-G[y]),1-G[y]/G[2000]))
    t('by buyer 2024',YB[-1]==2024 and round(BC[2024]/1000,1)==10.9 and round(BB[2024]/1000,1)==8.7,(BC[2024],BB[2024]))
    w=BB[2024]+sum(b[k][2024] for k in b if k in('United Kingdom','Norway','Switzerland','Ukraine','Albania','Belarus','Serbia','Iceland','Moldova','Bosnia and Herzegovina','North Macedonia')and 2024 in b[k]); t('by buyer, Europe wider',BC[2024]>w,w)
    whole=b[usn][2024]+b['Europe'][2024]; t('why the EU and not Europe: by buyer America + the sheet\'s own column Europe is ABOVE China',whole>BC[2024],(whole,BC[2024]))
    print('    by buyer above for good from',min(y for y in YB if all(BC[z]>BB[z] for z in YB if z>=y)))
    print('    ratio by start year',{y:round((CH[2024]-CH[y])/(BO[y]-BO[2024]),2) for y in range(1990,2021)})
    t('every start year 1990 to 2020: China adds more than they cut',all((CH[2024]-CH[y])>(BO[y]-BO[2024])>0 for y in range(1990,2021)),'')
    assert not (US[2024]>CH[2024]),'control 1'; assert not (CH[2000]>BO[2000]),'control 2'; print('controls: a false claim is seen as false')
    print('ALL OK' if not bad else bad); sys.exit(bool(bad))
# ---- the look
PAPER,INK,SEC,MUT,HAIR,ACC,ACCT='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20'
K=2; W=3000; M=135
from PIL import Image,ImageDraw,ImageFont
FD=(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/fonts/')
def font(fam,size,wt):
    f=ImageFont.truetype(FD+fam+'.woff2',int(size*K)); v=[]
    for a in f.get_variation_axes():
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(wt if 'eight' in n else min(a['maximum'],max(a['minimum'],size/4)))
    f.set_variation_by_axes(v); return f
class Card:
    def __init__(s,h): s.h=h; s.im=Image.new('RGB',(W*K,h*K),PAPER); s.d=ImageDraw.Draw(s.im)
    def t(s,x,y,txt,size,wt=400,col=INK,fam='inter',a='ls'):
        f=font(fam,size,wt); s.d.text((x*K,y*K),txt,font=f,fill=col,anchor=a); bb=s.d.textbbox((x*K,y*K),txt,font=f,anchor=a)
        assert bb[0]>=60*K and bb[2]<=(W-60)*K and bb[3]<=(s.h-20)*K,('cut off',txt,[q/K for q in bb]); return bb[2]/K
    def line(s,p,w,col): 
        q=[(x*K,y*K) for x,y in p]; s.d.line(q,fill=col,width=int(w*K),joint='curve')
        for x,y in (q[0],q[-1]): r=w*K/2; s.d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    def dot(s,x,y,r,col): s.d.ellipse(((x-r-9)*K,(y-r-9)*K,(x+r+9)*K,(y+r+9)*K),fill=PAPER); s.d.ellipse(((x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K),fill=col)
    def top(s,kick,title,sub):
        s.t(M,165,kick,72,600,MUT); s.line([(M,215),(W-M,215)],4,HAIR); y=410
        for l in title: s.t(M,y,l,186,650,INK,'newsreader'); y+=200
        s.t(M,y-42,sub,92,500,SEC); return y
    def foot(s,y,bold,src):
        s.line([(M,y),(W-M,y)],4,HAIR); y+=105
        for l in bold: s.t(M,y,l,82,650); y+=104
        y+=10
        for l in src: s.t(M,y,l,70,400,MUT); y+=88
    def save(s,n): s.im.resize((W,s.h),Image.LANCZOS).save(OUT+n)
def lines(name,h,kick,title,sub,c1,c2,ys,bold,src,cross,xt,mid):
    k=Card(h); y=k.top(kick,title,sub); x0,x1=M+20,2330; yt,yb=y+90,h-330-104*len(bold)-88*len(src)
    X=lambda v:x0+(v-ys[0])/(ys[-1]-ys[0])*(x1-x0); V=lambda m:yb-m/14000*(yb-yt)
    for g in(0,5,10): k.line([(M,V(g*1000)),(x1,V(g*1000))],4 if g else 6,HAIR if g else MUT); g and k.t(M,V(g*1000)-22,f'{g} billion tons' if g==10 else str(g),72,500,MUT)
    for v in xt: k.t(X(v),yb+92,str(v),76,500,SEC,a='ls' if v==ys[0] else 'ms')
    k.line([(X(v),V(c2[v])) for v in ys],16,INK); k.line([(X(v),V(c1[v])) for v in ys],24,ACC)
    k.dot(X(ys[-1]),V(c1[ys[-1]]),24,ACC); k.dot(X(ys[-1]),V(c2[ys[-1]]),20,INK)
    for s_,l in((c1,['China']),(c2,['America','and the EU'])):
        yy=V(s_[ys[-1]])+(0 if V(c2[ys[-1]])-V(c1[ys[-1]])>330 else -110 if s_ is c1 else 90); k.t(x1+60,yy+45,f'{s_[ys[-1]]/1000:.1f}',170,650,ACCT if s_ is c1 else INK,'newsreader')
        for i,q in enumerate(l): k.t(x1+60,yy+145+i*95,q,86,650)
    k.t(*[X(mid[0]),V(min(c2[v] for v in ys if mid[0]<=v<=mid[0]+(ys[-1]-ys[0])*.36))+105],'America and the EU',84,650); k.t(X(mid[1])+45,V(c1[mid[1]])+100,'China',84,650,ACCT)
    k.line([(X(cross[0]),V(12300)),(X(cross[0]),V(c1[cross[0]]))],5,MUT); k.dot(X(cross[0]),V(c1[cross[0]]),20,ACC); k.t(X(cross[0])+4,V(12300)-28,cross[1],80,600,SEC,a='rs')
    k.foot(h-150-104*len(bold)-88*len(src),bold,src); k.save(name)
EUL='The EU: its 27 countries of today, in every year.'; LAND='Metric tons, without forests and land use.'
SRC=[EUL,'Source: European Commission, EDGAR, in the World Bank\'s file of Dec. 16, 2026.']
BUY=['Charge every country for what it buys instead of what it','makes, and China still emits more: 10.9 to 8.7 in 2024.']
def card_main():
    lines('CARD.png',3300,'YEARLY CO2 EMISSIONS, 1970 TO 2024',['China emits more CO2 than','America and the EU combined'],'2024 against 2000: they cut 2.4 billion tons, China added 9.5.',CH,BO,Y,BUY,SRC+['What it buys: Global Carbon Budget 2026. '+LAND],(2010,'China passes them combined in 2010'),(1970,1980,1990,2000,2010,2024),(1976,1995))
if __name__=='__main__':
    if '--check' in sys.argv: check()
    tables(); card_main()
