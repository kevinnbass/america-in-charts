"""python3 build.py            writes tables/, CARD.png and both spares
python3 build.py --check    recomputes every printed number a second way, with controls that must fail; draws nothing"""
import os,sys; sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import data as d
OUT=os.path.join(H,'..','out'); r=round
def tables():
    T=os.path.join(H,'tables'); os.makedirs(T,exist_ok=True)
    with open(os.path.join(T,'share_of_america_1970_2025.tsv'),'w') as f:
        print('year','usa_dollars','france_dollars','italy_dollars','france_pct_of_usa','italy_pct_of_usa','france_pct_current_ppp','italy_pct_current_ppp',sep='\t',file=f)
        for y in d.YEARS: print(y,*[f'{d.C[c][y]:.0f}' for c in('USA','FRA','ITA')],*[f'{d.rel(D,c,y):.2f}' for D in(d.C,d.N) for c in('FRA','ITA')],sep='\t',file=f)
    with open(os.path.join(T,'italy_and_america_against_2000.tsv'),'w') as f:
        print('year','usa_dollars','italy_dollars','usa_pct_since_2000','italy_pct_since_2000','italy_pct_since_2000_world_bank','usa_pct_since_2000_world_bank',sep='\t',file=f)
        for y in d.YEARS: print(y,*[f'{d.C[c][y]:.0f}' for c in('USA','ITA')],*[f'{d.grow(D,c,2000,y):.2f}' for D,c in((d.C,'USA'),(d.C,'ITA'),(d.K,'ITA'),(d.K,'USA'))],sep='\t',file=f)
    with open(os.path.join(T,'growth_to_2025.tsv'),'w') as f:
        print('start_year','source','usa','france','italy','germany','britain',sep='\t',file=f)
        for y in range(1970,2025):
            for n,D in(('OECD volume, constant PPPs',d.C),('World Bank, constant 2015 dollars',d.K)): print(y,n,*[f'{d.grow(D,c,y):.2f}' for c in('USA','FRA','ITA','DEU','GBR')],sep='\t',file=f)
    with open(os.path.join(T,'western_europe_growth_1990_2025.tsv'),'w') as f:
        print('country','growth_pct_since_1990','growth_pct_since_1975','pct_of_usa_1975','pct_of_usa_1990','pct_of_usa_2025',sep='\t',file=f)
        for c in ['USA']+sorted(d.WEST,key=lambda c:-d.grow(d.K,c,1990)): print({'USA':'United States',**d.WEST}[c],f'{d.grow(d.K,c,1990):.2f}',f'{d.grow(d.K,c,1975):.2f}',*[f'{d.rel(d.K,c,y):.2f}' for y in(1975,1990,2025)],sep='\t',file=f)
def check():
    bad=[]
    def ok(n,v):
        print('ok  ' if v else 'FAIL',n); bad.append(n) if not v else None
    G=lambda D,c,y,a=2000:d.grow(D,c,a,y)
    T={('USA',2019):26,('ITA',2019):0,('USA',2025):40,('ITA',2025):9}
    # 1 printed numbers from the OECD file
    for (c,y),v in T.items(): ok(f'OECD {c} 2000 to {y}: {G(d.C,c,y):.2f} prints {v}',r(G(d.C,c,y))==v)
    ok('Italy 2019 not above 2000, OECD',d.C['ITA'][2019]<=d.C['ITA'][2000])
    ok('own-year prices in the foot 25 and 30',[r(d.gap(d.N,'ITA',y)) for y in(2000,2025)]==[25,30])
    # 2 other source: World Bank total GDP over population, own division
    wb=lambda c,y:d.TOT[c][y]/d.POP[c][y]
    for (c,y),v in T.items(): g=100*(wb(c,y)/wb(c,2000)-1); ok(f'World Bank total over people {c} {y}: {g:.2f} prints {v}',r(g)==v)
    # 3 other start and end years
    st=[a for a in range(1970,2019) if r(G(d.C,'ITA',2019,a))<=0]; ok(f'2019 no richer than {st[0]} to {st[-1]}, every year between',st==list(range(2000,2009)))
    en=[y for y in range(2001,2026) if d.C['ITA'][y]<d.C['ITA'][2000]]; ok(f'below 2000 in {en[0]} to {en[-1]}, every year between',en==list(range(2009,2021)))
    ok('America outgrew Italy to 2019 and to 2025 from every start 1970 to 2018 (OECD)',all(G(d.C,'USA',y,a)>G(d.C,'ITA',y,a) for y in(2019,2025) for a in range(1970,2019)))
    ok('America ahead of Italy in every year 2004 to 2025 against 2000 (spares)',all(G(d.C,'USA',y)>G(d.C,'ITA',y) for y in range(2004,2026)))
    import json; e=json.load(open(os.path.join(d.S,'eurostat_it_pc.json'))); T0=e['dimension']['time']['category']['index']; U=e['dimension']['unit']['category']['index']; at=lambda y:U['CLV20_EUR_HAB']*len(T0)+T0[str(y)]
    ok('2010 marked as a break: OECD B, Eurostat b',d.STATUS['ITA',2010]=='B' and e['status'].get(str(at(2010)))=='b')
    eu=100*(e['value'][str(at(2019))]/e['value'][str(at(2000))]-1); ok(f'Eurostat Italy 2000 to 2019: {eu:.2f} prints 0',r(eu)==0)
    ok('2010 against 2009, Italy (World Bank): output +1.5, people +0.4',[r(d.grow(D,'ITA',2009,2010),1) for D in(d.TOT,d.POP)]==[1.5,.4])
    gr=[a for a in range(1995,2019) if G(d.K,'GRC',2019,a)<0]; ok(f'Greece down to 2019 from start years {gr[0]} to {gr[-1]}, every year between',gr==list(range(2002,2012)))
    # 4 the numbers of the text
    import re; t=open(os.path.join(OUT,'1_TEXT__post_this.txt')).read()
    ok('numbers in the text: '+str(re.findall(r'\d+%?',t)),re.findall(r'\d+%?',t)==['2019','2000','2000','19','26%','2025','40%','9%'] and len(t.strip())<=280)
    # controls: these must be false
    ok('control: Italy WAS richer in 2019 than in 1995',G(d.C,'ITA',2019,1995)>5)
    ok('control: France fails the claim',G(d.C,'FRA',2019)>10)
    ok('control: a planted 27 is caught',r(G(d.C,'USA',2019))!=27)
    print('check:','FAILED '+str(bad) if bad else 'all passed'); return bool(bad)
if __name__=='__main__':
    if '--check' in sys.argv: sys.exit(check())
    tables(); import cards; [cards.draw(n) for n in('card','spare1','spare2')]
