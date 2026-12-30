"""python3 build/build.py : table and card from the saved FBI pages. --check : makes them again, compares, and counts a second way."""
import re,sys,html,os,subprocess
sys.dont_write_bytecode=True
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,P+'/build')
def read():
    D={}
    for f in('fbi2010_t8.html','fbi2014_t8.html','fbi2019_t8.html'):   # a later edition replaces the earlier one (2010)
        ys=None
        for tr in re.findall(r'<tr.*?</tr>',open(f'{P}/sources/{f}',errors='replace').read(),re.S):
            c=[re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip() for x in re.findall(r'<t[hd].*?</t[hd]>',tr,re.S)]
            if not c: continue
            if c[0]=='Weapons': ys=c[1:]
            elif ys:
                for y,v in zip(ys,c[1:]): D.setdefault(int(y),{})[c[0].rstrip('1')]=int(v.replace(',',''))
    return D
K={'all':'Total','guns':'Total firearms:','handguns':'Handguns','rifles':'Rifles','shotguns':'Shotguns','gun_type_unknown':'Firearms, type not stated','knives':'Knives or cutting instruments','hands_fists_feet':'Personal weapons (hands, fists, feet, etc.)'}
def table():
    D=read(); o=['year\t'+'\t'.join(K)+'\trifles_if_unknown_split']
    for y in sorted(D):
        d=D[y]; o.append(f'{y}\t'+'\t'.join(str(d[k]) for k in K.values())+'\t'+str(round(d['Rifles']*d['Total firearms:']/(d['Total firearms:']-d['Firearms, type not stated']))))
    return '\n'.join(o)+'\n'
def card():
    from look import Card,serif,sans,M,W,INK,INK2,MUTED,LINE,ACC,ACCT
    T=[l.split('\t') for l in table().split('\n')[1:-1]]; Y=[int(r[0]) for r in T]; g=lambda k:[int(r[1+list(K).index(k)]) for r in T]
    c=Card(3610); c.kicker('The AR-15 before the Supreme Court'); c.y+=60
    c.para("60% of mass shootings? The ban's own lawyer says 24%.",serif(192),lh=1.06); c.y+=62
    c.claim('Justice Sotomayor, December 2, 2026','"60 percent, in -- in modern times"','NO SOURCE NAMED',INK)
    c.claim('The lawyer defending the bans, same hearing','"about 24 percent of all mass shootings"','FOUR OR MORE KILLED',INK)
    c.y+=125; c.text(M,c.y,'And in all murders? Fists beat rifles, 2006 to 2019.',sans(104,700))
    c.y+=100; c.text(M,c.y,'People murdered in the U.S. in a year, by weapon',sans(80),MUTED)
    x0,x1,y0,y1=M+215,2170,c.y+1240,c.y+80; X=lambda y:x0+(x1-x0)*(y-Y[0])/(Y[-1]-Y[0]); V=lambda v:y0-(y0-y1)*v/2000
    for v in(0,500,1000,1500,2000): c.d.rectangle((x0,V(v),x1,V(v)+3),fill=LINE); c.text(x0-30,V(v)+26,f'{v:,}',sans(74),MUTED,'rs')
    for k,n1,col in(('knives','Knives',INK),('hands_fists_feet','Hands, fists, feet',INK),('rifles','Rifles of any kind',ACC)):
        v=g(k); pts=[(X(a),V(b)) for a,b in zip(Y,v)]; c.d.line(pts,fill=col,width=16,joint='curve')
        for p in pts: c.d.ellipse((p[0]-19,p[1]-19,p[0]+19,p[1]+19),fill=col)
        cc=ACCT if col==ACC else col; o={'hands_fists_feet':-75,'rifles':55}.get(k,0); c.text(x1+55,V(v[-1])-2+o,n1,sans(80,700),cc); c.text(x1+55,V(v[-1])+88+o,f'{v[-1]:,} in 2019',sans(76),cc)
    for a in(2006,2010,2014,2019): c.text(X(a),y0+100,str(a),sans(76),MUTED,'ms')
    c.y=y0+130; c.rule(40); c.para('All 14 years: rifles 4,725. Handguns, off this chart, 91,724.',sans(88,700),lh=1.3)
    c.y+=15; c.para('Sources: Supreme Court, No. 25-238, transcript, pages 28 and 130; FBI, Expanded Homicide Data Table 8. The lawyer put it at 50% when six or more are killed. Two briefs for the bans have 60% for all assault weapons in the 2020s. The gun type is unknown in 23% of gun murders, and in 38% from 2020 to 2024. Those five years: fists 3,441, rifles 2,458.',sans(70),MUTED,lh=1.32)
    print('height used',c.y,'of',c.h); assert c.y<c.h-40; c.save(P+'/cards/card.png')
if __name__=='__main__':
    t=table(); f=P+'/tables/murders_by_weapon.tsv'
    if '--check' in sys.argv:
        assert open(f).read()==t,'table differs'
        tx={n:subprocess.run(['python3','-I','-c','import re,sys,html;print(re.sub(r"\\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",open(sys.argv[1],errors="replace").read()))))',f'{P}/sources/{n}'],capture_output=True,text=True).stdout for n in('fbi2010_t8.html','fbi2014_t8.html','fbi2019_t8.html')}
        def line(n,lab,k=5): return [int(x.replace(',','')) for x in re.search(re.escape(lab)+r'(?: 1)?((?: [\d,]+){%d})'%k,tx[n]).group(1).split()]
        S={}
        for lab in('Rifles','Handguns','Knives or cutting instruments','Personal weapons (hands, fists, feet, etc.)'):
            S[lab]=sum(line('fbi2010_t8.html',lab)[:4])+sum(line('fbi2014_t8.html',lab))+sum(line('fbi2019_t8.html',lab))
        print('second count from the plain text:',S); assert list(S.values())==[4725,91724,23201,10322]
        v=re.sub(r'\s+',' ',re.sub(r'(?m)^\s*\d{1,2}\s','',subprocess.run(['pdftotext','-layout',P+'/sources/viramontes.pdf','-'],capture_output=True,text=True).stdout))
        for q in('60 percent, in -- in modern times','implicated in about 24 percent of all mass shootings','six fatalities or more, AR-15s are responsible for 50 percent'): assert q in v,q; print('in the transcript:',q)
        R=[l.split('\t') for l in t.split('\n')[1:-1]]; assert len(R)==14 and all(int(r[8])>int(r[9])>=int(r[4]) for r in R); print('fists above rifles in',len(R),'of 14 years, unknown guns split too. CHECK OK')
    else: open(f,'w').write(t); card()
