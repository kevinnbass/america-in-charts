"""python3 build/build.py : table and card from the saved files. --check : makes the table again and counts a second way."""
import csv,sys,os,re,json,html
sys.dont_write_bytecode=True
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,P+'/build')
def col(f): return {r[0]:float(r[-1]) for r in list(csv.reader(open(f'{P}/sources/{f}')))[1:]}
def table():
    s,t=col('owid_share.csv'),col('owid_tons.csv'); C={r[0]:r[1] for r in csv.reader(open(P+'/sources/owid_tons.csv'))}
    o=['country\ttons_a_year\tshare_percent']
    for k in sorted((k for k in t if C[k] and not C[k].startswith('OWID_') ),key=lambda k:-t[k]): o.append(f'{k}\t{t[k]:.0f}\t{100*t[k]/t["World"]:.3f}')
    return '\n'.join(o)+'\n'
def rivers():
    r=col('owid_rivers.csv'); return 'river\tshare_percent\n'+''.join(f'{k}\t{v:.3f}\n' for k,v in sorted(r.items(),key=lambda x:-x[1]))
def card():
    from look import Card,serif,sans,M,W,INK,INK2,MUTED,LINE,ACC,ACCT
    s=col('owid_share.csv'); n=lambda *k:round(4*sum(s[x] for x in k))
    G=[(n('Philippines'),INK),(n('India'),INK2),(n('Malaysia','China','Indonesia'),MUTED)]; G.append((399-sum(a for a,_ in G),'#c9c3b4')); G.append((1,ACC)); print(G)
    c=Card(3745); c.kicker('Plastic that rivers carry into the sea'); c.y+=60
    c.para('Of every 400 pounds of river plastic, America sends one.',serif(192),lh=1.06); c.y+=62
    c.claim('A map with four million views','"95% of ocean plastic comes from only 10 rivers"','FALSE')
    c.claim('All the rivers of America together','Every straw, bag and bottle they carry out','1 IN 400')
    cols,rw=25,16; cell=97; top=c.y+275; lab=[]; i=0
    for k,(a,cl) in enumerate(G):
        lab.append((M+(i/rw)*cell,a))
        for j in range(i,i+a):
            x=M+(j//rw)*cell; y=top+(j%rw)*cell; c.d.rectangle((x,y,x+cell-13,y+cell-13),fill=cl)
        i+=a
    f,g=sans(80,700),sans(76)
    for (x,a),(l1,l2) in zip(lab[:4],(('Philippines','36.4%'),('India','12.9%'),('Malaysia, China,','Indonesia 20.4%'),('Everybody else','30.3%'))): x+=175*(l1=='Everybody else'); c.text(x,top-140,l1,f); c.text(x,top-45,l2,g,INK2)
    yb=top+rw*cell; c.text(M+cols*cell+12,yb-22,'America',sans(72,700),ACCT); c.text(M+cols*cell-13,yb+85,'This one square.',sans(92,700),ACCT,'rs'); c.text(M,yb+85,'One square = 1 pound in 400',sans(80),MUTED)
    c.y=yb+110; c.rule(35); c.para('In this model, one river in Manila carries 26 times that.',sans(88,700),lh=1.3)
    c.y+=10; c.para('Source: Meijer and others, Science Advances, 2021, a model of 31,819 river mouths, by way of Our World in Data. By weight, without beach litter and fishing nets.',sans(70),MUTED,lh=1.3)
    print('height used',c.y,'of',c.h); assert c.y<c.h-30; c.save(P+'/cards/card.png')
if __name__=='__main__':
    if '--check' in sys.argv:
        assert open(P+'/tables/by_country.tsv').read()==table() and open(P+'/tables/top_50_rivers.tsv').read()==rivers()
        s,t,r=col('owid_share.csv'),col('owid_tons.csv'),col('owid_rivers.csv'); C={x[0]:x[1] for x in csv.reader(open(P+'/sources/owid_tons.csv'))}
        tot=sum(v for k,v in t.items() if C[k] and not C[k].startswith('OWID_')); us=t['United States']
        print('world',t['World'],'sum of countries',tot,'| US share: printed',s['United States'],'own',100*us/tot,'= 1 in',tot/us)
        print('Pasig against the US:',r['Pasig (Philippines)']/s['United States'],'| top ten rivers added:',sum(sorted(r.values())[-10:]),'| Asia',s['Asia'])
        assert 395<tot/us<410 and 25.5<r['Pasig (Philippines)']/s['United States']<26.5 and sum(sorted(r.values())[-10:])<20
        w=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',open(P+'/sources/owid_ocean.html').read())))
        for q in('just 18% of plastics','top 1,656 rivers','20% to 30% comes from marine sources'): assert q in w,q; print('article:',q)
        j=json.load(open(P+'/sources/epmc_schmidt.json'))['resultList']['result'][0]['abstractText']; assert 'The 10 top-ranked rivers transport 88-95% of the global load into the sea' in j; print('2017 abstract: found. CHECK OK')
    else: open(P+'/tables/by_country.tsv','w').write(table()); open(P+'/tables/top_50_rivers.tsv','w').write(rivers()); card()
