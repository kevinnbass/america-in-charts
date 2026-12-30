"""python3 build/build.py : table and card from the saved files. --check : makes the table again and counts a second way."""
import sys,os,re,subprocess
sys.dont_write_bytecode=True
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,P+'/build')
from xl import rows
def read():
    V={}
    for i,d in rows(P+'/sources/hstpov2.xlsx'):
        if 9<=i<=77:
            y=int(d['A'][:4]); V.setdefault(y,(int(d['B']),int(d['C']),float(d['D'])))   # two rows in 2013 and 2017: the first (newer method)
    S={}
    for i,d in rows(P+'/sources/hist08z2.xlsx'):
        a=str(d.get('A',''))
        if re.fullmatch(r'\d{4}',a) and int(a)<=2025: x=list(d.values()); S[int(a)]=(float(x[10]),float(x[11]))   # Medicaid, other means-tested
    return V,S
def table():
    V,S=read(); o=['year\tpeople_thousands\tpoor_thousands\tpoor_percent\tmedicaid_2017_dollars_bn\tother_means_tested_2017_dollars_bn\tboth_bn']
    for y in sorted(V): o.append(f'{y}\t{V[y][0]}\t{V[y][1]}\t{V[y][2]:.1f}\t'+(f'{S[y][0]}\t{S[y][1]}\t{sum(S[y]):.1f}' if y in S else '\t\t'))
    return '\n'.join(o)+'\n'
def card():
    from look import Card,serif,sans,M,W,INK,INK2,MUTED,LINE,ACC,ACCT
    V,S=read(); c=Card(3745); c.kicker('The War on Poverty, 1959 to 2025'); c.y+=60
    c.para('Poverty fell fast in nine years. Then it got stuck for 52.',serif(192),lh=1.06); c.y+=75
    c.claim('A post with 1.2 million views','Poverty is "almost identical to where Lyndon Johnson found it in 1964"','FALSE')
    c.claim('The Obama White House, 2014','"Poverty has declined by more than one-third since 1967"','TRUE, WITH THE HELP',INK)
    x0,x1=M+150,W-M-330; X=lambda y:x0+(x1-x0)*(y-1959)/66
    c.y+=115; c.text(M,c.y,'Americans in poverty, Census count',sans(88,700)); y1=c.y+70; y0=y1+780; Q=lambda v:y0-(y0-y1)*v/25
    for v in(0,10,20): c.d.rectangle((x0,Q(v),x1,Q(v)+3),fill=LINE); c.text(x0-25,Q(v)+26,f'{v}%',sans(74),MUTED,'rs')
    L=lambda a,b:[(X(y),Q(V[y][2])) for y in range(a,b+1)]
    c.d.line(L(1959,1964),fill=MUTED,width=14,joint='curve'); c.d.line(L(1973,2025),fill=INK,width=20,joint='curve'); c.d.line(L(1964,1973),fill=ACC,width=30,joint='curve')
    for y,cl in((1964,ACC),(1973,ACC),(2025,INK)): p=(X(y),Q(V[y][2])); c.d.ellipse((p[0]-28,p[1]-28,p[0]+28,p[1]+28),fill=cl)
    c.text(X(1964)+60,Q(19)-10,'19% in 1964',sans(92,700),ACCT); c.text(X(1973)-20,Q(11.1)+130,'11.1% in 1973',sans(92,700),ACCT); c.text(X(2025)+50,Q(10.2)-10,'10.2%',sans(92,700)); c.text(X(2025)+50,Q(10.2)+82,'in 2025,',sans(76),INK2); c.text(X(2025)+50,Q(10.2)+170,'lowest on',sans(70),INK2); c.text(X(2025)+50,Q(10.2)+250,'record',sans(70),INK2)
    c.y=y0+140; c.text(M,c.y,'Federal spending on Medicaid, food stamps and the like, after inflation',sans(82,700)); y1=c.y+50; y0=y1+385; mx=max(sum(v) for v in S.values()); bw=(x1-x0)/66*.72
    for y,v in S.items(): c.d.rectangle((X(y)-bw/2,y0-(y0-y1)*sum(v)/mx,X(y)+bw/2,y0),fill=ACC if y in(1973,2025) else '#c9c3b4')
    c.text(X(1973),y0-(y0-y1)*sum(S[1973])/mx-35,'$77 billion',sans(80,700),ACCT,'ms'); c.text(X(2025)+50,y0-(y0-y1)*sum(S[2025])/mx+75,'$937',sans(84,700),ACCT); c.text(X(2025)+50,y0-(y0-y1)*sum(S[2025])/mx+165,'billion',sans(80,700),ACCT)
    for y in(1964,1973,1990,2007,2025): c.text(X(y),y0+90,str(y),sans(76),MUTED,'ms')
    c.y=y0+110; c.rule(28); c.para('The Census count leaves out food stamps, Medicaid and tax credits.',sans(82,700),lh=1.3)
    c.y+=5; c.para('Sources: Census Bureau, Historical Poverty Table 2. OMB, Historical Table 8.2, means-tested entitlements in 2017 dollars. Council of Economic Advisers, January 2014.',sans(70),MUTED,lh=1.28)
    print('height used',c.y,'of',c.h); assert c.y<c.h-25; c.save(P+'/cards/card.png')
if __name__=='__main__':
    t=table(); f=P+'/tables/poverty_and_spending.tsv'
    if '--check' in sys.argv:
        assert open(f).read()==t; V,S=read()
        for y in(1964,1973,2025): print(y,'printed',V[y][2],'own',round(100*V[y][1]/V[y][0],2)); assert abs(V[y][2]-100*V[y][1]/V[y][0])<.06
        assert min((v[2],y) for y,v in V.items())==(10.2,2025); print('lowest year of',len(V),': 2025')
        r=sum(S[2025])/sum(S[1973]); print('spending 1973',sum(S[1973]),'2025',sum(S[2025]),'times',round(r,2),'| per person times',round(r*V[1973][0]/V[2025][0],2)); assert 12<=r<12.5
        a=re.sub(r'\s+',' ',subprocess.run(['pdftotext','-layout',P+'/sources/cea2014.pdf','-'],capture_output=True,text=True).stdout)
        for q in('declined from 25.8 percent in 1967 to 16.0 percent in 2012','rose from 27.0 percent to 28.7 percent between 1967','Poverty has declined by more than one-third since 1967'): assert q in a,q; print('report:',q)
        b=re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',open(P+'/sources/lbj64.html').read())); assert 'not only to relieve the symptom of poverty, but to cure it and, above all, to prevent it' in b; print('Johnson: found. CHECK OK')
    else: open(f,'w').write(t); card()
