"""python3 build/build.py : tables and the two cards from tables/people.tsv. --check : makes the tables again, counts a second way in SQL, finds the quotations, compares the pages with the tables."""
import sys,os,csv,re,sqlite3,collections
sys.dont_write_bytecode=True
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,P+'/build')
R=list(csv.DictReader(open(P+'/tables/people.tsv'),delimiter='\t'))
N=('reporter','editor','picture editor','producer'); ALL='newsroom, all four'; Y=[str(y) for y in range(2004,2027,2)]
G={'major':'13 household names','national':'other national magazines, sites, channels','public':'public television and radio stations','city':'city papers and chains','local':'other papers and stations','left':'openly left magazines','mags':'magazine houses','right':'outlets of the right'}
def count(rows):
    p=collections.defaultdict(lambda:[0,0])
    for r in rows: v=p[r['person']]; v[0]|=int(r['to_democrats']); v[1]|=int(r['to_republicans'])
    v=[tuple(x) for x in p.values()]; return len(v),v.count((1,0)),v.count((0,1)),v.count((1,1)),v.count((0,0))
def tables():
    h='people\tonly_to_democrats\tonly_to_republicans\tto_both\tto_neither'; f=lambda c:'\t'.join(map(str,c)); T={}
    o=['group\tjob\t'+h]
    for g in G:
        for j in N+(ALL,'another job'): o.append(f"{G[g]}\t{j}\t"+f(count([r for r in R if r['group']==g and (r['job'] in N if j==ALL else r['job']==j)])))
    T['by_job.tsv']=o; o=['group\toutlet\tjob\t'+h]
    for g in G:
        for n in sorted({r['outlet'] for r in R if r['group']==g}):
            for j in (ALL,'another job'): o.append(f"{G[g]}\t{n}\t{j}\t"+f(count([r for r in R if r['outlet']==n and (r['job'] in N if j==ALL else r['job']==j)])))
    T['by_outlet.tsv']=o; o=['group\tcycle\tjob\t'+h]
    for g in('major','right'):
        for y in Y:
            for j in('reporter','editor',ALL,'another job'): o.append(f"{G[g]}\t{y}\t{j}\t"+f(count([r for r in R if r['group']==g and r['cycle']==y and (r['job'] in N if j==ALL else r['job']==j)])))
    T['by_cycle.tsv']=o; return {k:'\n'.join(v)+'\n' for k,v in T.items()}
maj=lambda j:count([r for r in R if r['group']=='major' and r['job'] in j]); fox=lambda:count([r for r in R if r['outlet']=='Fox News' and r['job'] in N])
BLUE,RED='#275a82','#b04130'
def dots(c,d,r,per,step,x0,rad):
    for i in range(d+r):
        x=x0+step*(i%per)+rad; y=c.y+step*(i//per)+rad; c.d.ellipse((x-rad,y-rad,x+rad,y+rad),fill=BLUE if i<d else RED)
    c.y+=step*((d+r-1)//per+1)
FEW='These are the few who gave. Many newsrooms forbid it.'
SRC='Source: Federal Election Commission. Employer and job as the giver wrote them. Bans: Center for Public Integrity, 2016.'
THE13='The 13: New York Times, Washington Post, Wall Street Journal, Los Angeles Times, USA Today, AP, Reuters, Bloomberg, CNN, NBC, ABC, CBS, NPR.'
OUT="Not counted: video, photo and production editors, and those at Thomson Reuters, which also publishes law books, unless the job says news. Add Thomson Reuters without its law and tax editors: about 12 to 1. Add everybody: about 17 to 1."
def key(c,pre,size):
    from look import sans,M,INK2
    f,b=sans(size),sans(size,700); x=M
    for t,g,k in((pre+' ',f,INK2),('Democrats ',b,BLUE),('or ',f,INK2),('Republicans',b,RED)): c.text(x,c.y,t.strip(),g,k); x+=c.w(t,g)
def card1():
    from look import Card,serif,sans,M,W,INK,INK2,MUTED
    e,rp,fx=maj(('editor',)),maj(('reporter',)),fox(); c=Card(H1); c.kicker('Who newsroom staff give to, 2004 to 2026'); c.y+=50
    [c.para(t,serif(178),lh=1.08) for t in('At 13 news companies,',f'{e[1]} editors gave to Democrats.',f'{e[2]} to Republicans.')]; c.y+=150; key(c,'One dot is one person who gave to',86)
    for name,k in(('Editors',e),('Reporters',rp),('Fox News, the whole newsroom',fx)):
        c.rule(50); c.y+=122; c.text(M,c.y,name,sans(104,700)); s=str(k[2]); q=sans(122,700); c.text(W-M,c.y,s,q,RED,'rs'); c.text(W-M-c.w(s,q),c.y,f'{k[1]} : ',q,BLUE,'rs'); c.y+=44; dots(c,k[1],k[2],38,72,M,30)
    c.rule(45); c.para(FEW,sans(92,700),lh=1.3); c.y+=8
    c.para(OUT,sans(86),INK2,lh=1.26); c.y+=22; c.para(THE13+' '+SRC,sans(80),MUTED,lh=1.26); print('height used',c.y,'of',c.h); assert c.y<c.h-40; c.save(P+'/CARD.png')
def card2():
    from look import Card,serif,sans,M,W,INK,INK2,MUTED,LINE
    a=maj(N); c=Card(3500); c.y=80; c.kicker('Who newsroom staff give to, 2004 to 2026'); c.y+=30
    c.para(f'At 13 news companies, {a[1]} gave to Democrats, {a[2]} to Republicans.',serif(170),lh=1.06); c.y+=130
    c.text(M,c.y,'One dot is one reporter, editor or producer who',sans(84),INK2); c.y+=104; key(c,'gave to',84); c.y+=28
    short={'USA Today and Gannett':'USA Today, Gannett','NBC, MSNBC and CNBC':'NBC, MSNBC, CNBC'}
    names=sorted({r['outlet'] for r in R if r['group']=='major'},key=lambda n:(-count([r for r in R if r['outlet']==n and r['job'] in N])[1],n))
    for n in names+['Fox News']:
        k=count([r for r in R if r['outlet']==n and r['job'] in N]); c.d.rectangle((M,c.y+10,W-M,c.y+13),fill=LINE); y=c.y; c.text(M,y+106,short.get(n,n),sans(84,700 if n=='Fox News' else 500)); c.y=y+42 if (k[1]+k[2])>38 else y+57
        q=sans(88,700); s=str(k[2]); dots(c,k[1],k[2],38,42,M+840,18); c.text(W-M,y+106,s,q,RED,'rs'); c.text(W-M-c.w(s,q),y+106,f'{k[1]} : ',q,BLUE,'rs'); c.y=y+148
    c.rule(16); c.para(FEW,sans(88,700),lh=1.25); c.y+=5; c.para("A person who worked at two of them stands in both rows. Editors at Thomson Reuters are counted only if the job says news; 9 who wrote just 'editor' gave to Republicans. "+SRC,sans(80),MUTED,lh=1.24); print('height used',c.y,'of',c.h); assert c.y<c.h-40; c.save(P+'/CARD_BY_OUTLET.png')
H1=3460
def names13():
    o=[]
    for n in sorted({r['outlet'] for r in R if r['group']=='major'}|{'Fox News'}): k=count([r for r in R if r['outlet']==n and r['job'] in N]); o.append((n,{'USA Today and Gannett':'USA Today with Gannett','NBC, MSNBC and CNBC':'NBC with MSNBC and CNBC'}.get(n,n),str(k[1]),str(k[2])))
    return o
def check():
    for k,v in tables().items(): assert open(P+'/tables/'+k).read()==v,k; print('table made again, the same:',k)
    d=sqlite3.connect(':memory:'); d.execute('create table p(person,grp,outlet,job,cycle int,d int,r int,n int)'); d.executemany('insert into p values(?,?,?,?,?,?,?,?)',[tuple(r.values()) for r in R])
    def q(w): return d.execute(f"select count(*),sum(a=1 and b=0),sum(a=0 and b=1),sum(a=1 and b=1),sum(a=0 and b=0) from (select max(d) a,max(r) b from p where {w} group by person)").fetchone()
    nr="job in('reporter','editor','picture editor','producer')"
    for name,w,own,want in(('editors',"grp='major' and job='editor'",maj(('editor',)),(91,2)),('reporters',"grp='major' and job='reporter'",maj(('reporter',)),(204,21)),('13 newsrooms',"grp='major' and "+nr,maj(N),(375,34)),('Fox News',"outlet='Fox News' and "+nr,fox(),(10,18)),('editors, by the narrow sorting, elections of 2014 and later',"grp='major' and job='editor' and cycle>=2014",count([r for r in R if r['group']=='major' and r['job']=='editor' and r['cycle']>='2014']),(59,0))):
        assert q(w)==own and own[1:3]==want,(name,q(w),own); print(name,'people, D, R, both, neither:',own)
    t=open(P+'/sources/cpi_2016_sentences.txt').read()
    for s in('under no circumstances should they donate money to political organizations or political campaigns','while some journalists do give politicians money, the vast majority do not','more than 96 percent'): assert s in t,s; print('found:',s)
    M=list(csv.DictReader(open(P+'/tables/merged_people.tsv'),delimiter='\t')); ids={r['person'] for r in R}
    assert len(M)==5 and all(m['kept'] in ids and m['merged_into_it'] not in ids for m in M); print('5 doubles merged')
    E=list(csv.DictReader(open(P+'/tables/editors_one_by_one.tsv'),delimiter='\t')); z=[sum(int(e[k]) for e in E) for k in list(E[0])[1:]]; assert z==[91,2,75,1,10],z; print('editors one by one:',z)
    for e in E: assert (int(e['counted_to_democrats']),int(e['counted_to_republicans']))==count([r for r in R if r['outlet']==e['outlet'] and r['job']=='editor'])[1:3],e
    AZ=list(csv.DictReader(open(P+'/tables/arizona_2022.tsv'),delimiter='\t')); f=sum(a['outlet']=='Fox News' for a in AZ); assert (len(AZ)-f,f)==(6,1); print('Arizona lines:',len(AZ)-f,'at the 13,',f,'at Fox')
    TR=[l.split('\t') for l in open(P+'/tables/thomson_reuters_editors.tsv').read().splitlines()[1:]]; o=[sum(int(x[k]) for x in TR if 'law' not in x[0]) for k in(1,2)]; assert (91+o[0],2+o[1])==(149,12),o; print('with Thomson Reuters, no law or tax editors:',91+o[0],2+o[1])
    docs={k:open(P+'/'+k).read() for k in('README.md','ALT.txt','LIMITS.md')}
    for k,w in(('README.md',('91 editors','| 94 | 91 | 2 |','| 231 | 204 | 21 |','| 419 | 375 | 34 |','| 29 | 10 | 18 |','75 to 1','370 to 22','133 to 14','149 to 12','44 to 9','$137,400')),('ALT.txt',('12 to 1','91 ','204 ','21 ','375 ','34 ','10 ','18 ','17 to 1')),('LIMITS.md',('$137,400','Arizona','133 to 14'))):
        for x in w: assert x in docs[k],(k,x)
    for k,t in docs.items():
        for x in('92 editors','207','380','134,700','22 years','largest','biggest'): assert x not in t,(k,x)
    for n in names13(): assert re.search(n[1]+r' '+n[2]+' to '+n[3],docs['ALT.txt']),n
    print('numbers in README, ALT and LIMITS agree with the tables'); print('CHECK OK')
if __name__=='__main__':
    if '--check' in sys.argv: check()
    else:
        for k,v in tables().items(): open(P+'/tables/'+k,'w').write(v)
        card1(); card2()
