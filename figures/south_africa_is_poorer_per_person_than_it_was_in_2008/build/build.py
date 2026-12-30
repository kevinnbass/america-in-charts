"""python3 build.py            makes ../tables and draws ../CARD.png from the saved sources (drawing needs Pillow with woff2)
python3 build.py --check    makes the tables again and compares them, counts each number a second way,
                            looks for the quoted passages in the extracts and checks the sums in MANIFEST.sha256"""
import gzip,hashlib,json,os,re,struct,sys,zipfile
from xml.etree import ElementTree as ET
sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'sources'); T=os.path.join(H,'..','tables')
def wb(ind):
    d={}
    for r in json.load(gzip.open(os.path.join(S,f'wb_{ind}.json.gz'),'rt',encoding='utf8'))[1]:
        if r['value'] is not None: d.setdefault(r['countryiso3code'],{})[int(r['date'])]=r['value']
    return d
C={c['id']:c for c in json.load(open(os.path.join(S,'wb_countries.json'),encoding='utf8'))[1]}
REAL={k for k,c in C.items() if c['region']['value']!='Aggregates'}
NAME={k:c['name'] for k,c in C.items()}
NAME.update({'VEN':'Venezuela','VNM':'Vietnam','TUR':'Turkey','CIV':'Ivory Coast','EGY':'Egypt','IRN':'Iran','COD':'DR Congo','RUS':'Russia','KOR':'South Korea','SOM':'Somalia','ARE':'U.A. Emirates'})
G=wb('NY.GDP.PCAP.KD'); P=wb('SP.POP.TOTL'); Z,W=G['ZAF'],G['WLD']; YEARS=range(1960,2026)
def change(c,a,b=2025): return 100*(G[c][b]/G[c][a]-1)
BIG=sorted(c for c in REAL if P.get(c,{}).get(2025,0)>10e6)
BOTH=[c for c in BIG if c in G and 2008 in G[c] and 2025 in G[c]]
RANK=sorted(BOTH,key=lambda c:change(c,2008))
def ystep(y): return 100*(Z[y]/Z[y-1]-1)
def tables():
    ppp=wb('NY.GDP.PCAP.PP.KD')['ZAF']; a=wb('EG.ELC.ACCS.ZS')['ZAF']; l=wb('SP.DYN.LE00.IN')['ZAF']; pov=wb('SI.POV.DDAY')['ZAF']
    f=lambda d,y,n: f'{d[y]:.{n}f}' if y in d else ''
    out={}
    out['output_per_person.tsv']=[['year','south_africa_2015_dollars','world_2015_dollars','south_africa_change_percent','south_africa_ppp_2021_dollars']]+[[y,f(Z,y,2),f(W,y,2),f'{ystep(y):.2f}' if y>1960 else '',f(ppp,y,2)] for y in YEARS]
    out['countries_over_10_million_2008_to_2025.tsv']=[['place_from_the_bottom','country','output_per_person_2008','output_per_person_2025','change_percent','people_2025']]+[[i+1,NAME[c],f'{G[c][2008]:.2f}',f'{G[c][2025]:.2f}',f'{change(c,2008):.1f}',f'{P[c][2025]:.0f}'] for i,c in enumerate(RANK)]
    out['poverty_life_expectancy_electricity.tsv']=[['year','under_3_dollars_a_day_percent','life_expectancy','people_with_electricity_percent']]+[[y,f(pov,y,1),f(l,y,1),f(a,y,1)] for y in range(1990,2025)]
    out['start_years.tsv']=[['start_year','change_to_2025_percent','change_if_2025_were_3.5_percent_higher','change_if_2025_were_5.9_percent_higher','world_change_percent']]+[[y,f'{change("ZAF",y):.1f}',f'{100*(Z[2025]*1.035/Z[y]-1):.1f}',f'{100*(Z[2025]*1.059/Z[y]-1):.1f}',f'{change("WLD",y):.1f}'] for y in range(1960,2025)]
    u=UN()
    out['second_source_united_nations.tsv']=[['year','south_africa_2020_dollars','world_2020_dollars']]+[[y,f'{u[0][y]:.2f}',f'{u[1][y]:.2f}'] for y in range(1970,2025)]
    return {n:''.join('\t'.join(map(str,r))+'\n' for r in t) for n,t in out.items()}
def sheet(fn,who):
    ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z=zipfile.ZipFile(os.path.join(S,fn)); ss=[]
    if 'xl/sharedStrings.xml' in z.namelist(): ss=[''.join(t.text or '' for t in si.iter(ns+'t')) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    head=None
    for r in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(ns+'row'):
        v=[]
        for c in r:
            x=c.find(ns+'v'); t=x.text if x is not None else ''.join(q.text or '' for q in c.iter(ns+'t')); v.append(ss[int(t)] if c.get('t')=='s' else t)
        if '1970' in v: head=v
        if head and len(v)>1 and v[1]==who: return {int(h):float(x) for h,x in zip(head,v) if re.fullmatch(r'\d{4}',h or '')}
def UN(): return sheet('un_gdp_per_capita_constant_countries.xlsx','South Africa'),sheet('un_gdp_per_capita_constant_regions.xlsx','World')

def second():
    """each number of the picture, the page and the texts again: own division of totals, the UN's own series, purchasing power"""
    t=wb('NY.GDP.MKTP.KD'); own=lambda c,y:t[c][y]/P[c][y]; r=lambda c,a,b:100*(own(c,b)/own(c,a)-1); u,w=UN(); q=wb('NY.GDP.PCAP.PP.KD'); ppp=q['ZAF']
    big=[c for c in BIG if c in t and 2008 in t[c] and 2025 in t[c]]; poor=[c for c in big if own(c,2025)<own(c,2008)]
    dn=lambda s,a,b:[y for y in range(a,b+1) if s[y]<s[y-1]]; o={y:own('ZAF',y) for y in YEARS}; sh=lambda y:round(100*own('ZAF',y)/own('WLD',y))
    pov,le,el=(wb(i)['ZAF'] for i in('SI.POV.DDAY','SP.DYN.LE00.IN','EG.ELC.ACCS.ZS'))
    everyone=[c for c in REAL if c in G and 2008 in G[c] and 2025 in G[c]]
    return [('South Africa 2008 to 2025: -6.3%',round(r('ZAF',2008,2025),1)==-6.3),('the same in purchasing power',round(100*(ppp[2025]/ppp[2008]-1),1)==-6.3),
     ('world 2008 to 2025: +31.2%',round(r('WLD',2008,2025),1)==31.2),('UN series 2008 to 2024: -4.9%, world +27%',(round(100*(u[2024]/u[2008]-1),1),round(100*(w[2024]/w[2008]-1)))==(-4.9,27)),
     ('dollars 1960, 1994, 2008, 2025',[[round(own(c,y)) for y in(1960,1994,2008,2025)] for c in('ZAF','WLD')]==[[3993,4258,6010,5629],[3666,6943,9262,12156]]),
     ('1994 to 2008: +41%, UN too',round(r('ZAF',1994,2008))==41==round(100*(u[2008]/u[1994]-1))),('1994 to 2025: +32%',round(r('ZAF',1994,2025))==32),
     ('down in 9 of 12 years, 2014 to 2025',dn(o,2014,2025)==[2014,2015,2016,2018,2019,2020,2023,2024,2025]),('UN has the same years to 2024',dn(u,2014,2024)==dn(o,2014,2024)),
     ('2018 -0.14%, 2025 -0.21%',(round(ystep(2018),2),round(ystep(2025),2))==(-.14,-.21)),('up in 14 of 15 years, 1994 to 2008',len(dn(o,1994,2008))==1),
     ('down in 10 of 12 years, 1982 to 1993; 1981 to 1993 -23.7%; 2013 to 2025 -8.8%',(len(dn(o,1982,1993)),round(r('ZAF',1981,1993),1),round(r('ZAF',2013,2025),1))==(10,-23.7,-8.8)),
     ('95 countries over 10 million, 89 with both years, 78 richer, 11 poorer',(len(BIG),len(big),len(big)-len(poor),len(poor))==(95,89,78,11)),('all places: 32 of 195 poorer',(sum(change(c,2008)<0 for c in everyone),len(everyone))==(32,195)),
     ('share of the world average 109, 61, 65, 46%',[sh(y) for y in(1960,1994,2008,2025)]==[109,61,65,46]),('in purchasing power 96 and 64%',[round(100*ppp[y]/q['WLD'][y]) for y in(2008,2025)]==[96,64]),
     ('5% more in 2025: still 1.6% under 2008; 5.9% more: 0.8%; turns at 6.8%',(round(100*(o[2025]*1.05/o[2008]-1),1),round(100*(o[2025]*1.059/o[2008]-1),1),round(100*(o[2008]/o[2025]-1),1))==(-1.6,-.8,6.8)),
     ('under $3 a day 37.0% in 2008, 17.4% in 2022',(round(pov[2008],1),round(pov[2022],1))==(37.0,17.4)),('life expectancy 56 and 66',(round(le[2008]),round(le[2024]))==(56,66)),('electricity 58% in 1996, 90% in 2024',(round(el[1996]),round(el[2024]))==(58,90))]
HARV,OUTL='harvard_growth_through_inclusion_2023_extract.txt','worldbank_poverty_outlook_south_africa_2023_extract.txt'     # only the passages; the sums of the full copies: sources.tsv
PASSAGES=[(HARV,4,'spend two years conducting independent research'),(HARV,21,'The fundamental reason that growth has slowed over the last fifteen years is a collapse of state capabilities to provide the public goods on which the economy depends'),
 (HARV,20,'the inefficient spatial structure of the economy'),(HARV,22,'can explain around 40% of South Africa’s growth slowdown'),(HARV,41,'this would overlook the direct ways that gridlock, ideology, and overburdening have contributed'),
 (HARV,50,'the most immediate binding constraint on South Africa’s growth'),(HARV,52,'In 1998, the Department of Minerals and Energy commissioned a white paper on the power sector'),(HARV,52,'would soon run out by 2007 if there were no additional investments in generation'),
 (HARV,52,'no new investments in generation were carried out'),(OUTL,1,'reaching close to 9 hours daily in 2022')]
def passages():
    L=[]
    for f,p,q in PASSAGES:
        x=' '.join(b for h,b in re.findall(r'\n\[(page[^\]]*)\]\n(.*?)(?=\n\[page|\Z)',open(os.path.join(S,f),encoding='utf8').read(),re.S) if str(p) in re.findall(r'\d+',h.split('sheet')[1]))
        L.append((f'{f[:7]} sheet {p}: {q[:60]}',q in re.sub(r'\s+',' ',x)))
    return L
def files():
    root=os.path.join(H,'..'); m=dict(reversed(l.rstrip('\n').split('  ',1)) for l in open(os.path.join(root,'MANIFEST.sha256'),encoding='utf8'))
    have={os.path.relpath(os.path.join(d,f),root) for d,_,fs in os.walk(root) for f in fs}-{'MANIFEST.sha256'}
    good=all(hashlib.sha256(open(os.path.join(root,n),'rb').read()).hexdigest()==h for n,h in m.items() if n in have)
    w,h=struct.unpack('>II',open(os.path.join(root,'CARD.png'),'rb').read(24)[16:])
    return [('MANIFEST.sha256 names every file and every sum fits',have==set(m) and good),(f'CARD.png {w} by {h}',w>=3000 and h<=1.25*w)]
# ---- the picture
PAPER,INK,INK2,MUTED,LINE,ACC,ACCT,GREY,GREYD='#faf9f5','#141413','#4a4843','#77736a','#e1dcd0','#c96442','#9a3e20','#b3ada0','#8f8a7e'
WD,HT,MX,SS=3000,3500,140,2
def draw(out):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(WD*SS,HT*SS),PAPER); d=ImageDraw.Draw(im)
    def font(sz,w,serif=False):
        f=ImageFont.truetype(os.path.join(H,'fonts','newsreader.woff2' if serif else 'inter.woff2'),int(sz*SS)); v=[]
        for a in f.get_variation_axes():
            n=a['name']; n=n.decode() if isinstance(n,bytes) else n; v.append(w if 'eight' in n else min(a['maximum'],max(a['minimum'],sz/4)))
        f.set_variation_by_axes(v); return f
    def t(x,y,s,sz,w=400,c=INK,serif=False,a='ls',halo=0):
        assert sz>=74; f=font(sz,w,serif); n=f.getlength(s)/SS; l=x-(n if a[0]=='r' else n/2 if a[0]=='m' else 0); assert l>=MX-5 and l+n<=WD-MX+5,(s,l,l+n)
        d.text((x*SS,y*SS),s,font=f,fill=c,anchor=a,stroke_width=halo*SS,stroke_fill=PAPER); return n
    def rect(x0,y0,x1,y1,c): d.rectangle([x0*SS,y0*SS,x1*SS,y1*SS],fill=c)
    def line(p,c,w): d.line([(x*SS,y*SS) for x,y in p],fill=c,width=w*SS,joint='curve')
    def dot(x,y,r,c):
        for q,k in((r+8,PAPER),(r,c)): d.ellipse([(x-q)*SS,(y-q)*SS,(x+q)*SS,(y+q)*SS],fill=k)
    usd=lambda v:f'${v:,.0f}'; pc=lambda c:round(change(c,2008))
    x=MX
    for ch in 'OUTPUT PER PERSON, 1960 TO 2025': x+=t(x,170,ch,74,600,MUTED)+7
    rect(MX,212,WD-MX,216,LINE)
    t(MX,440,'South Africa is poorer',214,650,INK,True); t(MX,668,'per person than in 2008',214,650,INK,True)
    t(MX,832,'What the average person produces in a year, after inflation',88,400,INK2)
    X0,X1,T,B=MX,WD-MX,950,3130; fx=lambda y:X0+30+(y-1960)/65*(X1-X0-60); fy=lambda v:B-v/12700*(B-T)
    for v in(3000,6000,9000,12000): rect(X0,fy(v)-1.5,X1,fy(v)+1.5,LINE); t(X0,fy(v)-18,usd(v),78,400,MUTED)
    t(X0,B-18,'$0',78,400,MUTED); rect(X0,B,X1,B+4,INK2)
    for y in(1994,2008): line([(fx(y),fy(Z[y])+40),(fx(y),B)],GREY,4)
    line([(fx(y),fy(W[y])) for y in YEARS],GREY,14); line([(fx(y),fy(Z[y])) for y in YEARS],ACC,20)
    for y in(2008,2025): dot(fx(y),fy(W[y]),22,GREYD); dot(fx(y),fy(Z[y]),28,ACC)
    t(fx(1998),fy(8150),'The world',104,700,INK2,a='rs')
    t(X1,fy(8050),f'+{pc("WLD")}%',180,650,INK2,True,'rs'); t(X1,fy(8050)+100,'since 2008',80,400,INK2,a='rs')
    t(fx(1969),fy(3850),'South Africa',104,700,ACCT)
    t(fx(2008),fy(Z[2008])-54,usd(Z[2008]),88,700,ACCT,a='ms'); e=fy(Z[2025])
    t(X1,e+120,usd(Z[2025]),88,700,ACCT,a='rs'); t(X1,e+306,f'\u2212{abs(pc("ZAF"))}%',180,650,ACCT,True,'rs'); t(X1,e+400,'since 2008',80,600,ACCT,a='rs')
    t(fx(1994)+26,fy(1500),'Apartheid',78,400,INK2); t(fx(1994)+26,fy(1500)+92,'ends',78,400,INK2)
    for y in(1960,1970,1980,1994,2008,2025):
        k=y in(2008,2025); t(X0 if y==1960 else X1 if y==2025 else fx(y),B+100,str(y),80,600 if k else 400,INK if k else MUTED,a='ls' if y==1960 else 'rs' if y==2025 else 'ms')
    rect(MX,3316,WD-MX,3320,LINE); t(MX,3428,'Source: World Bank, GDP per capita in constant 2015 dollars, December 2026.',74,400,MUTED)
    im.resize((WD,HT),Image.LANCZOS).save(out,optimize=True); print(os.path.basename(out),WD,HT)
if __name__=='__main__':
    t=tables(); os.makedirs(T,exist_ok=True)
    if '--check' in sys.argv:
        same=sorted(os.listdir(T))==sorted(t) and all(open(os.path.join(T,n),encoding='utf8').read()==x for n,x in t.items()); L=[('tables made again: the same',same)]+second()+passages()+files()
        for n,ok in L: print('OK   ' if ok else 'WRONG',n)
        ok=all(k for _,k in L); print(f'ALL {len(L)} OK' if ok else 'NOT OK'); sys.exit(not ok)
    for n,x in t.items(): open(os.path.join(T,n),'w',encoding='utf8').write(x); print(n,x.count('\n')-1,'rows')
    draw(os.path.join(H,'..','CARD.png'))
