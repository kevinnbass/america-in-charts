"""build.py : tables and card anew.  build.py --check : reads the text, the tables, the card's words and this page, and counts every number in them again from the saved files, by country name and by the Global Carbon Budget's own EU27 column; then runs make.py --check, which adds up the 27 countries one by one."""
import json,os,re,subprocess,sys
H=os.path.dirname(os.path.abspath(__file__)); S=H+'/sources/'; T=H+'/tables/'; U,E,C='United States','European Union','China'
def wb(f):
    d={}
    for x in json.load(open(S+f,encoding='utf-8'))[1]:
        if x['value'] is not None: d.setdefault(x['country']['value'],{})[int(x['date'])]=x['value']
    return d
def sheet(f):
    R=[l.rstrip('\n').split('\t') for l in open(S+f,encoding='utf-8')]; h=next([v.strip() for v in r] for r in R if 'China' in r)
    return lambda k,y:float(next(r for r in R if r[0]==str(y))[h.index(k)] or 0)*3.664
c,p=wb('wb_co2_all.json'),wb('wb_co2_pc_all.json'); Y=range(1970,2025); b=lambda y:c[U][y]+c[E][y]; a=lambda y:c[C][y]
def person():
    return 'year\tchina_t\tusa_t\teu27_t\n'+''.join(f'{y}\t{p[C][y]:.3f}\t{p[U][y]:.3f}\t{p[E][y]:.3f}\n' for y in Y)
def check():
    bad=[]
    def t(n,ok,v=''): print('ok ' if ok else 'BAD',n,v); ok or bad.append(n)
    g,q=sheet('gcb2026_territorial_emissions.tsv'),sheet('gcb2026_consumption_emissions.tsv'); gb=lambda y:g('USA',y)+g('EU27',y); qb=lambda y:q('USA',y)+q('EU27',y)
    cut=lambda f,y0,y1:1-f(y1)/f(y0); per=lambda y0:(a(2024)-a(y0))/(b(y0)-b(2024)); heads=lambda k:c[k][2024]/p[k][2024]
    both=b(2024)/(heads(U)+heads(E)); buy=qb(2024)/(heads(U)+heads(E)); buyc=q(C,2024)/heads(C); hist=lambda k:sum(g(k,y) for y in range(1850,2026))/1000
    # 1. the text, sentence by sentence
    s=[x for x in open(H+'/../out/1_TEXT__post_this.txt',encoding='utf-8').read().strip().split('\n') if x]
    t('text, 1: China above both together',s[0]=='China emits more CO2 than America and the European Union combined.' and a(2024)>b(2024) and g(C,2025)>gb(2025),(a(2024),b(2024)))
    t('text, 2: also by what is bought',s[1]=='Charge every country for what it buys, not what it makes, and China still emits more.' and q(C,2024)>qb(2024),(q(C,2024),qb(2024)))
    m=re.fullmatch(r'Together, America and the EU cut their CO2 by (a tenth|a fifth|a quarter|a third|half) from (\d{4}) to (\d{4})\.',s[2]); w={'a tenth':.1,'a fifth':.2,'a quarter':.25,'a third':1/3,'half':.5}
    t('text, 3: the cut',bool(m) and abs(cut(b,int(m[2]),int(m[3]))-w[m[1]])<.01,cut(b,2000,2024))
    m=re.fullmatch(r'For every ton they cut, China added over (one|two|three|four|five)\.',s[3]); w='zero one two three four five'.split()
    t('text, 4: tons added for each ton cut',bool(m) and w.index(m[1])<per(2000)<w.index(m[1])+1,per(2000)); t('text has four sentences',len(s)==4)
    # 2. the tables, cell by cell
    R=[l.rstrip('\n').split('\t') for l in open(T+'co2_1970_2024.tsv')][1:]; t('table of the card',len(R)==55 and all([float(v) for v in r[1:4]]==[a(int(r[0])),c[U][int(r[0])],c[E][int(r[0])]] and abs(float(r[4])-b(int(r[0])))<.001 for r in R))
    R=[l.rstrip('\n').split('\t') for l in open(T+'co2_by_buyer.tsv')][1:]; t('table by buyer',len(R)==35 and all(abs(float(r[1])-q(C,int(r[0])))<.051 and abs(float(r[2])-qb(int(r[0])))<.051 for r in R)); t('table per person',open(T+'co2_per_person.tsv').read()==person())
    # 3. the words of the card, and every number on the page
    k=1000; k_=f'2024 against 2000: they cut {(b(2000)-b(2024))/k:.1f} billion tons, China added {(a(2024)-a(2000))/k:.1f}.'; code=open(H+'/make.py').read()
    first=min(y for y in Y if all(a(z)>b(z) for z in Y if z>=y)); gfirst=min(y for y in range(1990,2026) if all(g(C,z)>gb(z) for z in range(y,2026))); qfirst=min(y for y in range(1990,2025) if all(q(C,z)>qb(z) for z in range(y,2025)))
    for x in (k_,f'and China still emits more: {q(C,2024)/k:.1f} to {qb(2024)/k:.1f} in 2024.',f'China passes them combined in {first}'): t('card: '+x,x in code)
    page=open(H+'/../README.md',encoding='utf-8').read()
    for x in (f'In 2024 China emitted {a(2024)/k:.1f} billion tons of CO2. America and the European Union together emitted {b(2024)/k:.1f}.',f'Charged for what they buy, it is {q(C,2024)/k:.1f} against {qb(2024)/k:.1f}.',f'From 2000 to 2024 the yearly emissions of America and the EU fell by {(b(2000)-b(2024))/k:.1f} billion tons, {100*cut(b,2000,2024):.0f}%, and China\'s rose by {(a(2024)-a(2000))/k:.1f}.',
        f'{p[U][2024]:.1f} tons against {p[C][2024]:.1f} in 2024',f'the EU, {p[E][2024]:.1f}',f'together are at {both:.1f} tons a person',f'{buy:.1f} tons a person in America and the EU, {buyc:.1f} in China',
        f'America {hist("USA"):.0f} billion tons, the EU {hist("EU27"):.0f}, China {hist(C):.0f}',f'{per(1990):.1f} from 1990, {per(2005):.1f} from 2005, {per(2007):.1f} from 2007',f'America alone cut {100*(1-c[U][2024]/c[U][2000]):.0f}%, the EU {100*(1-c[E][2024]/c[E][2000]):.0f}%',f'By what they buy, the two cut {100*cut(qb,2000,2024):.1f}%',
        f'{(q("USA",2024)+q("Europe",2024))/k:.1f} billion tons against China\'s {q(C,2024)/k:.1f}',f'grew {100*(g(C,2025)/g(C,2024)-1):.1f}% in 2025',f'{g(C,2025)/k:.1f} billion tons against {gb(2025)/k:.1f} in 2025',f'passes them in {gfirst}, not {first}',f'by what is bought, for good in {qfirst}',
        f'a decrease of {re.search(r"decrease by ([0-9.]+%)",open(S+"gcb2026_news_china.txt",encoding="utf-8").read())[1]} in 2026'): t('page: '+x,x in page)
    n=json.load(open(S+'wb_co2_meta.json'))[1][0]; t('the series is CO2 without forests and land use','excluding LULUCF' in n['name'] and 'dataset_ghg2024' in n['sourceOrganization'])
    assert not c[U][2024]>a(2024) and not a(2009)>b(2009) and not per(2005)>3; print('controls: three false claims are seen as false')
    r=subprocess.run([sys.executable,'-B',H+'/make.py','--check']).returncode
    print('ALL OK' if not bad and not r else f'FAILED: {bad or "make.py"}'); sys.exit(bool(bad or r))
if __name__=='__main__':
    if '--check' in sys.argv: check()
    open(T+'co2_per_person.tsv','w').write(person()); sys.exit(subprocess.run([sys.executable,'-B',H+'/make.py']).returncode)
