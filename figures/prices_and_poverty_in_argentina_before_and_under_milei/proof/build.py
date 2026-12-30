"""build.py [--check] : tables and cards from INDEC's saved files (prices: serie_ipc_divisiones.csv; poverty: cuadros_pobreza_sep2026.xls).
Run: python build.py   (--check: recompute, compare with the .tsv on disk and with INDEC's printed changes, draw nothing)"""
import csv,sys,xlrd
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent; OUT=D.parent/'out'
F=(__import__('os').path.dirname(__import__('os').path.abspath(__file__)) + '/fonts/')
PAPER,INK,INK2,MUTED,LINE,ACC,ACCT='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20'
MON='Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
num=lambda s: float(str(s).replace(',','.'))
def prices():
    r=[x for x in csv.reader(open(D/'serie_ipc_divisiones.csv',encoding='latin1'),delimiter=';') if x[1]=='NIVEL GENERAL' and x[7]=='Nacional']
    r.sort(key=lambda x:x[3]); I=[(x[3],num(x[4]),x[5],x[6]) for x in r]; o=[]
    for i,(p,v,m,y) in enumerate(I):
        cm=100*(v/I[i-1][1]-1) if i else None; cy=100*(v/I[i-12][1]-1) if i>=12 else None
        if cm is not None: assert abs(cm-num(m))<0.0501,(p,cm,m)
        if cy is not None: assert abs(cy-num(y))<0.0501,(p,cy,y)
        o.append((p,v,num(m) if i else None,num(y) if i>=12 else None))
    months=[a[0] for a in o]; assert len(o)==120 and months[0]=='201612' and months[-1]=='202611'
    return o
def poverty():
    s=xlrd.open_workbook(D/'cuadros_pobreza_sep2026.xls').sheet_by_name('Cuadro 1')
    rows=[[str(c) for c in s.row_values(i) if c!=''] for i in range(s.nrows)]
    h=next(r for r in rows if r and r[0]=='Indicador')[1:]; p=next(r for r in rows if r and r[0].strip()=='Personas')[1:]
    assert len(h)==len(p)==20; o=[]
    for a,b in zip(h,p):
        y=[w for w in a.replace('*','').split() if w.startswith('20') and len(w)==4][0]; o.append((y+('H1' if a.strip().startswith('1') else 'H2'),num(b)))
    assert o[0][0]=='2016H2' and o[-1][0]=='2026H1' and [k for k,_ in o]==sorted(k for k,_ in o); return o
def tables():
    P,V=prices(),poverty()
    return {'prices_monthly.tsv':'month\tindex_dec2016_100\tchange_on_month_pct\tchange_on_year_pct\n'+''.join('\t'.join('' if c is None else str(c) for c in r)+'\n' for r in P),
            'poverty_half_years.tsv':'half_year\tpeople_in_poverty_pct\n'+''.join(f'{a}\t{b}\n' for a,b in V)},P,V
def font(k,z,w):
    f=ImageFont.truetype(F+k+'.woff2',z); f.set_variation_by_axes([w,72] if k=='newsreader' else [32 if z>60 else 14,w]); return f
class Card:
    def __init__(s,kick,title,sub,h=3250):
        s.W,s.H,s.M=3000,h,135; s.im=Image.new('RGB',(s.W,h),PAPER); s.d=ImageDraw.Draw(s.im)
        x=s.M
        for ch in kick: s.d.text((x,110),ch,font=font('inter',72,600),fill=MUTED); x+=s.d.textlength(ch,font=font('inter',72,600))+9
        s.d.line((s.M,225,s.W-s.M,225),fill=LINE,width=5); y=290
        for parts in title:
            x=s.M
            for t,c in parts: s.d.text((x,y),t,font=font('newsreader',192,650),fill=c); x+=s.d.textlength(t,font=font('newsreader',192,650))
            assert x<s.W-s.M,(parts,x); y+=206
        s.t(s.M,y+35,sub,84,400,INK2); s.y=y+175
    def t(s,x,y,t,z=80,w=400,c=INK,a='la',bg=False):
        b=s.d.textbbox((x,y),t,font=font('inter',z,w),anchor=a); assert b[0]>=s.M-70 and b[2]<=s.W-s.M+12 and b[3]<=s.H-40,(t,b)
        if bg: s.d.rectangle((b[0]-14,b[1]-10,b[2]+10,b[3]+10),fill=PAPER)
        s.d.text((x,y),t,font=font('inter',z,w),fill=c,anchor=a); return b
    def axis(s,top,bot,mx,ticks,x0):
        s.Y=lambda v: bot-(bot-top)*v/mx
        for v in ticks:
            s.d.line((x0,s.Y(v),s.W-s.M,s.Y(v)),fill=LINE if v else INK2,width=4); s.t(x0-24,s.Y(v),f'{v}%',72,400,MUTED,'rm')
    def foot(s,lines,y):
        s.d.line((s.M,y,s.W-s.M,y),fill=LINE,width=5); y+=38
        for t,z,w,c in lines: s.t(s.M,y,t,z,w,c); y+=int(z*1.36)
    def save(s,n): s.im.save(OUT/n)
SRC='Source: INDEC, Argentina\'s statistics office. '
def main_card(P):
    c=Card('ARGENTINA · CONSUMER PRICES',[[("Argentina's prices rose 12.8%",INK)],[("the month before Milei.",INK)],[("Now it's 1.5%.",ACCT)]],'Price rise in each single month, January 2017 to November 2026')
    R=P[1:]; x0=340; bw=(c.W-c.M-x0)/len(R); top,bot=c.y+110,2700; c.axis(top,bot,26,(0,5,10,15,20,25),x0); X=lambda i:x0+i*bw
    k={r[0]:i for i,r in enumerate(R)}; j=k['202312']
    for i,r in enumerate(R): c.d.rectangle((X(i)+3,c.Y(r[2]),X(i)+bw-3,bot),fill=ACC if i>=j else INK)
    c.d.line((X(j)-1,top-90,X(j)-1,bot),fill=INK2,width=5)
    for y in range(2017,2027): c.t(X(k[f'{y}01']+5.5),bot+28,str(y),72,400,MUTED,'ma')
    yy=c.Y(12.8); c.t(X(j)-50,yy-190,'12.8%',130,700,INK,'ra',True); c.t(X(j)-430,yy-172,'Nov. 2023,',74,400,INK2,'ra',True); c.t(X(j)-430,yy-86,'last full month before him',74,400,INK2,'ra',True)
    yy=c.Y(25.5); c.t(X(j+1)+40,yy-22,'25.5%',130,700,ACCT,'la',True); [c.t(X(j+1)+40,yy+130+86*q,l,74,400,INK2,'la',True) for q,l in enumerate(('Dec. 2023: he takes','office and devalues','the peso'))]
    n=k['202611']; c.t(c.W-c.M,c.Y(9.4),'1.5%',130,700,ACCT,'ra',True); c.t(c.W-c.M,c.Y(9.4)+146,'Nov. 2026',74,400,INK2,'ra',True); c.d.line((X(n)+bw/2,c.Y(9.4)+250,X(n)+bw/2,c.Y(1.5)-16),fill=INK2,width=5)
    c.foot([('Poverty: 41.7% of people in late 2023, 52.9% at the peak, 32.3% in early 2026.',76,600,INK),(SRC+'Poverty: 31 urban areas, second half',70,400,MUTED),('of 2023, first half of 2024, first half of 2026 (provisional).',70,400,MUTED)],2840); c.save('CARD.png')
def spare1(V):
    c=Card('ARGENTINA · POVERTY',[[('41.7% of Argentines were',INK)],[('poor when Milei took over.',INK)],[("In early 2026: 32.3%.",ACCT)]],'Share of people in poverty, each half-year from late 2016 to early 2026')
    x0=340; bw=(c.W-c.M-60-x0)/len(V); top,bot=c.y+110,2700; c.axis(top,bot,55,(0,10,20,30,40,50),x0); j=[a for a,_ in V].index('2024H1')
    for i,(a,b) in enumerate(V):
        x=x0+i*bw; c.d.rectangle((x+10,c.Y(b),x+bw-10,bot),fill=ACC if i>=j else INK)
        if a in('2016H2','2017H2','2020H2','2022H1','2023H2','2024H1','2025H2','2026H1'): c.t(x+bw/2,c.Y(b)-16,f'{b:.1f}',70,600,INK,'mb')
        if a.endswith('H1'): c.t(x+bw,bot+28,a[:4],72,400,MUTED,'ma') if a!='2026H1' else c.t(x+bw/2,bot+28,'2026',72,400,MUTED,'ma')
    x=x0+j*bw; c.d.line((x,top-90,x,c.Y(52.9)-90),fill=INK2,width=5); c.t(x-30,top-100,'Milei takes office Dec. 2023',74,400,INK2,'ra')
    c.foot([('From 2020 through 2023 it was never below 36.5%.',76,600,INK),(SRC+'31 urban areas. First bar: second half of 2016.',70,400,MUTED),('First half of 2026 is provisional.',70,400,MUTED)],2840); c.save('SPARE_1.png')
def spare2(P):
    c=Card('ARGENTINA · CONSUMER PRICES',[[('The year before Milei,',INK)],[('prices rose 161%.',INK)],[('The last year: 32%.',ACCT)]],'Price rise over the past 12 months, December 2017 to November 2026')
    R=P[12:]; x0=400; top,bot=c.y+110,2700; c.axis(top,bot,300,(0,50,100,150,200,250,300),x0); X=lambda i:x0+i*(c.W-c.M-20-x0)/(len(R)-1); k={r[0]:i for i,r in enumerate(R)}; j=k['202311']
    q=[(X(i),c.Y(r[3])) for i,r in enumerate(R)]; c.d.line(q[:j+1],fill=INK,width=16,joint='curve'); c.d.line(q[j:],fill=ACC,width=16,joint='curve')
    def dot(i,co): x,y=q[i]; c.d.ellipse((x-28,y-28,x+28,y+28),fill=PAPER); c.d.ellipse((x-20,y-20,x+20,y+20),fill=co)
    dot(j,INK); dot(k['202404'],ACC); dot(k['202611'],ACC)
    for y in range(2018,2027): c.t(X(k[f'{y}01']+5),bot+28,str(y),72,400,MUTED,'ma')
    x,y=q[j]; c.t(x-150,y-110,'160.9%',130,700,INK,'ra',True); c.t(x-150,y+40,'Nov. 2023, last full',74,400,INK2,'ra',True); c.t(x-150,y+126,'month before Milei',74,400,INK2,'ra',True)
    x,y=q[k['202404']]; c.t(x+110,y-60,'289.4%',130,700,ACCT,'la',True); c.t(x+110,y+90,'April 2024, peak',74,400,INK2,'la',True)
    x,y=q[k['202611']]; c.t(c.W-c.M,y-290,'31.9%',130,700,ACCT,'ra'); c.t(c.W-c.M,y-140,'Nov. 2026',74,400,INK2,'ra',True)
    c.foot([('From 2018 through 2021 it was never above 57.3%.',76,600,INK),(SRC+'National index, all items.',70,400,MUTED)],2840); c.save('SPARE_2.png')
if __name__=='__main__':
    T,P,V=tables(); p={r[0]:r for r in P}; v=dict(V)
    assert (p['202311'][2],p['202312'][2],p['202611'][2],p['202311'][3],p['202611'][3],p['202404'][3])==(12.8,25.5,1.5,160.9,31.9,289.4)
    assert (v['2023H2'],v['2024H1'],v['2025H2'],v['2026H1'])==(41.7,52.9,28.2,32.3) and max(v.values())==52.9
    assert min(v[a] for a in v if '2020H1'<=a<='2023H2')==36.5 and max(r[2] for r in P[1:])==25.5
    y=[r[3] for r in P if '201801'<=r[0]<='202112']; assert len(y)==48 and max(y)==57.3
    if '--check' in sys.argv:
        for n,t in T.items(): assert (D/n).read_text()==t,n
        a=dict(p); 
        print('check ok:',len(P)-1,'months,',len(V),'half-years; own division of the index equals INDEC\'s printed change in every month')
    else:
        for n,t in T.items(): (D/n).write_text(t)
        main_card(P); spare1(V); spare2(P); print('built')
