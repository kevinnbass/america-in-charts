"""python3 proof/make.py --check    every number of the text, the card and the page, counted again from the saved UN and World Bank files (standard library only)
python3 proof/make.py            writes the two tables and the card anew (Pillow that reads woff2)"""
import os,sys,csv,json
H=os.path.dirname(os.path.abspath(__file__)); P=H; OUT=os.path.join(os.path.dirname(H),'out')
PAPER,INK,INK2,MUTED,LINE,ACC,ACCT,GREY='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20','#b3ada0'
WD,MX,SS=3000,140,2
def un(f):
    R=list(csv.reader(open(os.path.join(P,f),encoding='utf-8-sig'))); Y=[int(y) for y in R[0][7:]]
    return {r[0]:{y:float(v) for y,v in zip(Y,r[7:]) if v} for r in R[1:]}
RATE,CNT=un('unodc_rates.csv'),un('unodc_counts.csv')
wbj=lambda f:{(x['countryiso3code'],int(x['date'])):x['value'] for x in json.load(open(os.path.join(P,f)))[1] if x['value'] is not None}
WB,POP=wbj('wb_homicide_4.json'),wbj('wb_pop.json')
NAME={'SLV':'El Salvador','USA':'United States of America'}
def series(c):  # UN portal where it has the year, the World Bank copy of the same UN series before
    d={y:v for (k,y),v in WB.items() if k==c and 1994<=y<2003}; d.update(RATE[NAME[c]]); return d
E,U=series('SLV'),series('USA')
rank=lambda y:sorted(RATE,key=lambda c:-RATE[c].get(y,-1))[:sum(y in RATE[c] for c in RATE)]
def table():
    src=lambda d,y:'' if y not in d else 'World Bank copy' if y<2003 else 'UN'
    L=['year\tel_salvador_rate\tfrom\tusa_rate\tfrom\tel_salvador_victims\tusa_victims']
    for y in range(1994,2025):
        n=lambda c:int(CNT[NAME[c]][y]) if y in CNT[NAME[c]] else ''
        L.append(f"{y}\t{E[y]:.2f}\t{src(E,y)}\t{f'{U[y]:.2f}' if y in U else ''}\t{src(U,y)}\t{n('SLV')}\t{n('USA')}")
    return '\n'.join(L)+'\n'
def ranks():
    a,b=rank(2015),rank(2023); L=['country_or_territory\trate_2015\tplace_2015\trate_2023\tplace_2023']
    pl=lambda q,c,y:1+sum(RATE[k][y]>RATE[c][y] for k in q) if c in q else ''
    for c in a+sorted(set(b)-set(a)):
        L.append(f"{c}\t{f'{RATE[c][2015]:.2f}' if c in a else ''}\t{pl(a,c,2015)}\t{f'{RATE[c][2023]:.2f}' if c in b else ''}\t{pl(b,c,2023)}")
    return '\n'.join(L)+'\n'
TABLES={'murder_rates_1994_2024.tsv':table,'every_country_2015_and_2023.tsv':ranks}
POST="""In 2015, El Salvador had the highest murder rate in the world.

It was {times} times America's.

By 2023, El Salvador's murder rate was lower than America's.

El Salvador did it in {years} years."""
def claims(e,u,post):
    """the four sentences of the post against two lines of rates; every one has to hold"""
    first=min(y for y in e if y in u and e[y]<u[y]) if any(y in u and e[y]<u[y] for y in e) else 0
    words={6:'six',7:'seven',8:'eight',9:'nine'}
    return first==2023 and post.strip()==POST.format(times=round(e[2015]/u[2015]),years=words.get(first-2015,'?'))
def check():
    bad=[]; ok=lambda n,b:(print('ok ' if b else 'BAD',n),b or bad.append(n))
    text=open(os.path.join(OUT,'1_TEXT__post_this.txt'),encoding='utf-8').read(); r15,r23=rank(2015),rank(2023)
    for f,make in TABLES.items(): ok(f'{f} is what the saved files give',open(os.path.join(P,f),encoding='utf-8').read()==make())
    ok(f'the text: first in 2015, {E[2015]/U[2015]:.1f} times America, below it in 2023 for the first time, {2023-2015} years',r15[0]=='El Salvador' and claims(E,U,text))
    ok(f'the card: {E[2015]:.2f}, {E[2023]:.2f}, {U[2023]:.2f}, {E[2024]:.2f} print as 108, 5.1, 5.8, 3.3',(f'{E[2015]:.0f}',f'{E[2023]:.1f}',f'{U[2023]:.1f}',f'{E[2024]:.1f}')==('108','5.1','5.8','3.3'))
    ok(f'the card: {len(r15)} countries and territories in 2015 ({len(r23)} in 2023)',(len(r15),len(r23))==(134,108))
    ok('the card: no US figure for 2003 to 2005 and 2024',[y for y in range(1994,2025) if y not in U]==[2003,2004,2005,2024] and all(y in E for y in range(1994,2025)))
    ok(f'2024 {E[2024]} is under every US year on the card (lowest {min(U.values()):.2f})',E[2024]<min(U.values()))
    # second way: victims divided by the World Bank's population
    q=lambda c,y:CNT[NAME[c]][y]/POP[c,y]*1e5
    ok(f'second way, victims by population: 2015 {q("SLV",2015):.1f} / {q("USA",2015):.2f} = {q("SLV",2015)/q("USA",2015):.1f}',round(q('SLV',2015)/q('USA',2015))==22)
    ok(f'second way, 2023: {q("SLV",2023):.2f} < {q("USA",2023):.2f}',q('SLV',2023)<q('USA',2023))
    al={x['countryiso3code']:x['value'] for x in json.load(open(os.path.join(P,'wb_homicide_all.json')))[1] if x['date']=='2015' and x['value'] is not None and x['countryiso3code']}
    ok(f'second way, World Bank copy, 2015: first of {len(al)} rows (regions included)',max(al,key=al.get)=='SLV')
    ok('World Bank and UN agree in every shared year',all(abs(WB[c,y]-RATE[NAME[c]][y])<.006 for c in NAME for y in RATE[NAME[c]] if (c,y) in WB))
    # the numbers under "What this page does not show"
    done=(E[2015]-E[2021])/(E[2015]-E[2023]); ok(f'{done:.0%} of the fall was done by 2021; {E[2018]:.1f} in 2018 is half of 2015',f'{done:.0%}'=='88%' and round(E[2018]/E[2015],2)==.5)
    ok(f'2022: {E[2022]:.1f} against {U[2022]:.1f}',(f'{E[2022]:.1f}',f'{U[2022]:.1f}')==('7.9','6.5'))
    ok('the World Bank copy ends in 2022 for El Salvador',max(y for c,y in WB if c=='SLV')==2022)
    ok(f'victims: {CNT["El Salvador"][2023]:.0f} in 2023, {CNT["El Salvador"][2024]:.0f} in 2024',(CNT['El Salvador'][2023],CNT['El Salvador'][2024])==(321,209))
    more=458/3.7/POP['SLV',2023]*1e5; ok(f'458 deaths in custody over about 3.7 years add {more:.1f}: {E[2023]+more:.1f} in 2023, {E[2024]+more:.1f} in 2024',f'{E[2023]+more:.0f}'=='7' and E[2023]+more>U[2023]>E[2024]+more)
    ok('control: 5.9 for El Salvador in 2023 fails',not claims({**E,2023:5.9},U,text))
    ok('control: 5.5 for America in 2015 fails',not claims(E,{**U,2015:5.5},text))
    ok('control: "21 times" in the text fails',not claims(E,U,text.replace('22 times','21 times')))
    print('ALL OK' if not bad else f'FAILED: {bad}'); return not bad
def font(sz,w=400,serif=False):
    f=ImageFont.truetype(os.path.join(H,'fonts','newsreader.woff2' if serif else 'inter.woff2'),int(sz*SS)); v=[]
    for a in f.get_variation_axes():
        n=a['name']; n=n.decode() if isinstance(n,bytes) else n
        v.append(w if 'eight' in n else min(a['maximum'],max(a['minimum'],sz/4)))
    f.set_variation_by_axes(v); return f
class Card:
    def __init__(s,h): s.h=h; s.im=Image.new('RGB',(WD*SS,h*SS),PAPER); s.d=ImageDraw.Draw(s.im)
    def t(s,x,y,txt,sz,w=400,c=INK,serif=False,a='ls',halo=0):
        assert sz>=70; f=font(sz,w,serif); wd=f.getlength(txt)/SS
        l=x-(wd if a[0]=='r' else wd/2 if a[0]=='m' else 0); assert l>=60 and l+wd<=WD-60 and y<=s.h-30,(txt,l,l+wd)
        s.d.text((x*SS,y*SS),txt,font=f,fill=c,anchor=a,stroke_width=halo*SS,stroke_fill=PAPER); return wd
    def rect(s,x0,y0,x1,y1,c): s.d.rectangle([x0*SS,min(y0,y1)*SS,x1*SS,max(y0,y1)*SS],fill=c)
    def line(s,pts,c,w): s.d.line([(x*SS,y*SS) for x,y in pts],fill=c,width=int(w*SS),joint='curve')
    def dot(s,x,y,r,c): s.d.ellipse([(x-r-8)*SS,(y-r-8)*SS,(x+r+8)*SS,(y+r+8)*SS],fill=PAPER); s.d.ellipse([(x-r)*SS,(y-r)*SS,(x+r)*SS,(y+r)*SS],fill=c)
    def head(s,kick,title,sub):
        x=MX
        for ch in kick.upper(): x+=s.t(x,170,ch,70,600,MUTED)+7
        s.rect(MX,212,WD-MX,216,LINE); y=400; z=200
        while max(font(z,650,True).getlength(l) for l in title)/SS>WD-2*MX: z-=2
        for l in title: s.t(MX,y,l,z,650,INK,True); y+=int(z*1.06)
        y-=int(z*1.06)-145
        for l in sub: s.t(MX,y,l,84,400,INK2); y+=108
        return y
    def foot(s,text):
        f=font(70); lines=['']
        for w in text.split():
            q=(lines[-1]+' '+w).strip(); lines=lines[:-1]+[q] if f.getlength(q)/SS<=WD-2*MX else lines+[w]
        y=s.h-70-94*(len(lines)-1); s.rect(MX,y-112,WD-MX,y-108,LINE)
        for l in lines: s.t(MX,y,l,70,400,MUTED); y+=94
    def save(s,f): s.im.resize((WD,s.h),Image.LANCZOS).save(f,optimize=True); print(f,WD,s.h,round(s.h/WD,3))
def runs(d,ys):  # split at missing years: a gap stays a gap
    out=[[]]
    for y in ys:
        if y in d: out[-1].append(y)
        elif out[-1]: out.append([])
    return [r for r in out if r]
TITLE=['El Salvador had the world\'s','highest murder rate.','Now America\'s is higher.']
SRC='Source: UN Office on Drugs and Crime, intentional homicides'
def card(out):
    c=Card(3700); c.head('Murder, 1994 to 2024',TITLE,['Murders a year for every 100,000 people'])
    X0,X1,T,B=MX,WD-MX,1130,3130; fx=lambda y:X0+150+(y-1994)/30*(X1-X0-190); fy=lambda v:B-v/145*(B-T)
    for v in(50,100): c.rect(X0,fy(v)-1.5,X1,fy(v)+1.5,LINE); c.t(X0,fy(v)-18,str(v),72,400,MUTED)
    c.rect(X0,B,X1,B+4,INK2)
    for r in runs(U,range(1994,2025)): c.line([(fx(y),fy(U[y])) for y in r],INK2,14)
    c.line([(fx(y),fy(E[y])) for y in range(1994,2025)],ACC,22)
    c.dot(fx(2015),fy(E[2015]),28,ACC)
    c.t(fx(2015)-60,fy(E[2015])+10,f'{E[2015]:.0f}',210,650,ACCT,True,'rs',halo=12); c.t(fx(2015)-60,fy(E[2015])+105,'in 2015, highest',76,600,ACCT,a='rs',halo=12); c.t(fx(2015)-60,fy(E[2015])+195,'in the world',76,600,ACCT,a='rs',halo=12)
    c.t(fx(1997.6),fy(118),'El Salvador',110,700,ACCT,halo=12); c.t(fx(1997),fy(13),'America',110,700,INK2,halo=12)
    x=X1; c.t(x,fy(134),'In 2023',84,600,INK,a='rs')
    c.t(x,fy(134)+200,f'{U[2023]:.1f}',200,650,INK2,True,'rs'); c.t(x,fy(134)+290,'America',76,600,INK2,a='rs')
    c.t(x,fy(134)+500,f'{E[2023]:.1f}',200,650,ACCT,True,'rs'); c.t(x,fy(134)+590,'El Salvador',76,600,ACCT,a='rs')
    c.line([(fx(2023),fy(134)+630),(fx(2023),fy(U[2023])-34)],GREY,5)
    c.dot(fx(2023),fy(E[2023]),20,ACC)
    for y in(1994,2004,2015,2023): c.t(fx(y),B+96,str(y),76,600 if y in(2015,2023) else 400,INK if y in(2015,2023) else MUTED,a='ms')
    c.foot(SRC+f', data portal; 1994 to 2002 from the World Bank\'s copy. 2015: 134 countries and territories. No US figure for 2003 to 2005 and 2024. El Salvador in 2024: {E[2024]:.1f}.')
    c.save(os.path.join(out,'CARD.png'))
if __name__=='__main__':
    if '--check' in sys.argv: sys.exit(0 if check() else 1)
    from PIL import Image,ImageDraw,ImageFont
    for f,make in TABLES.items(): open(os.path.join(P,f),'w',encoding='utf-8').write(make())
    card(OUT)
