"""python3 build/build.py          makes the tables again from the saved papers and draws both cards (needs Pillow)
python3 build/build.py --check     recounts everything in a second way and changes nothing
--retractions FILE                 also recounts the Retraction Watch table (a 69 MB file, not stored here; address and sha256 in sources.tsv)"""
import re,os,sys,csv,gzip
sys.dont_write_bytecode=True
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,H+'/build')
rd=lambda f:open(H+'/'+f,encoding='utf-8').read()
# The office printed 2006 to 2021 as a picture (sources/ori_case_stats_2006_2021.jpg). Typed from it, one list a printed row; the printed totals test the typing.
PIC=dict(findings=[14,10,11,11,9,13,14,11,13,14,7,7,14,7,10,3],declined=[6,5,2,26,13,11,9,18,17,12,7,7,26,18,26,26],
 no_misconduct=[14,13,2,6,9,5,12,10,10,8,10,8,13,16,12,12],closed_early=[39,70,50,44,38,43,46,85,47,61,19,24,21,28,30,52])
TOT=[73,98,65,87,69,72,81,124,87,95,43,46,74,69,78,93]
def report(y):
    """the one line of a report page with the four outcomes"""
    t=rd(f'sources/ori_report_{y}_outcomes.txt'); L=[[int(x) for x in l.split()] for l in t.splitlines() if re.fullmatch(r'\s*\d+(\s+\d+){3}\s*',l)]
    m=re.search(r'closed cases \((\d+)\) and administrative closures \((\d+)\)',re.sub(r'\s+',' ',t)); closed,early=int(m[1]),int(m[2])
    off=1 if y==2022 else 0   # 2022: the outcomes add up to 41, the note says 42; its footnote: one respondent was found in two cases
    row=[l for l in L if l[0]==early and sum(l[1:])==closed-off]; assert len(row)==1,(y,L,closed,early); a=row[0]
    if y==2024: return dict(closed_early=a[0],no_misconduct=a[1],findings=a[2],declined=a[3])   # order on the 2024 page
    return dict(closed_early=a[0],no_misconduct=a[1],declined=a[2],findings=a[3])
def rows():
    R=[]
    for i in range(16):
        d={k:v[i] for k,v in PIC.items()}; assert sum(d.values())==TOT[i],2006+i; R.append((2006+i,'calendar',d))
    for y in (2022,2023,2024,2025): R.append((y,'fiscal' if y<2024 else 'calendar',report(y)))
    return R
def table(R):
    o='year\tkind_of_year\tfindings\tdeclined\tno_misconduct\tclosed_early\ttotal\n'
    for y,k,d in R: o+=f"{y}\t{k}\t{d['findings']}\t{d['declined']}\t{d['no_misconduct']}\t{d['closed_early']}\t{sum(d.values())}\n"
    return o
def retr(path):
    csv.field_size_limit(10**9); op=gzip.open if path.endswith('.gz') else open
    raw=op(path,'rt',encoding='utf-8',errors='replace',newline='').read(); R=list(csv.DictReader(raw.splitlines(True)))
    X=[r for r in R if r['RetractionNature']=='Retraction']; T={}
    has=lambda r,p:bool(re.search(p,r['Reason']))
    for r in X:
        y=int(re.search(r'/(\d{4})',r['RetractionDate'])[1]); a=T.setdefault(y,[0]*5); c=[z.strip() for z in r['Country'].split(';')]
        for i,b in enumerate((1,has(r,'Paper Mill'),has(r,r'Falsification/Fabrication|Manipulation of (Images|Data|Results)|Misconduct (by Author|- Official)'),'China' in c,'United States' in c)): a[i]+=b
    # second way: no csv reader, the end of each record read backwards by pattern
    n=len(re.findall(r'\d+/\d+/\d{4}(?: \d+:\d+)?,[^\n]*?,Retraction,',raw))
    o='retraction_year\tretractions\tpaper_mill\tfaked_manipulated_or_misconduct\tan_author_in_China\tan_author_in_the_United_States\n'+''.join(f'{y}\t'+'\t'.join(map(str,T[y]))+'\n' for y in sorted(T))
    return o,len(X),n
def check():
    R=rows(); assert table(R)==rd('tables/outcomes_2006_2025.tsv'); L=[l.split('\t') for l in rd('tables/outcomes_2006_2025.tsv').splitlines()[1:]]
    f=sum(int(l[2]) for l in L); d=sum(int(l[3]) for l in L); assert (f,d)==(196,389)
    t=re.sub(r'\s+',' ',rd('sources/ori_report_2025_outcomes.txt')); assert 'an institution found that research misconduct occurred' in t and '43 82 2' in t and 'administrative actions were sufficient' in t
    t=re.sub(r'\s+',' ',rd('sources/ori_case_closures_text.txt')); assert 'evidentiary weaknesses of the case, lack of ORI jurisdiction' in t and 'lack of significance of the misconduct' in t
    m=re.search(r'includes (\d+) cases with research misconduct findings, (\d+) cases in which ORI declined',t); assert (int(m[1]),int(m[2]))==(3,26)  # 2021 again, in words
    t=re.sub(r'\s+',' ',rd('sources/ori_1993_1997_disposition.txt')); assert 'in 10 instances where the institution did find scientific misconduct' in t and re.search(r'Misconduct 10 63% 11 42% 24 59% 17 45% 14 48% 76',t)
    F=[l.split('\t') for l in rd('tables/findings_1993_2005.tsv').splitlines()[1:]]; assert sum(int(a[1]) for a in F[:5])==76
    b=re.sub(r'\s+',' ',rd('sources/bmj_2026_screening.txt')); assert '10 511 flagged papers, representing 2% of US' in b and '177 907 of 497 672' in b and 'approximately 0.7' in b
    assert round(261245/2647471*100,2)==9.87 and round(177907/497672*100)==36
    assert 'any allegations of fraud' in rd('sources/casrai_nih_director.txt')
    P=[l.split('\t') for l in rd('tables/pubmed_articles_and_retractions.tsv').splitlines()[1:]]
    for y,a,r,q in P: assert abs(int(r)/int(a)*1e4-float(q))<.006
    print('check: 20 years add up to the office\'s own totals; findings',f,'declined',d,'; quotations found; 1993-1997: 76 and 10')
    if '--retractions' in sys.argv:
        o,n,m=retr(sys.argv[sys.argv.index('--retractions')+1]); assert o==rd('tables/retractions_by_year.tsv'); print('retractions',n,'; by pattern',m); assert abs(n-m)<=n*.001
def bars(c,R,h):
    from look import sans,INK,ACC,ACCT,MUTED,INK2,LINE,M,W
    n=len(R); step=(W-2*M)/n; bw=int(step*.40); top=c.y+90; base=top+h; mx=82
    for i,(y,k,d) in enumerate(R):
        x=int(M+i*step+step*.08)
        for j,(v,col,tc) in enumerate(((d['findings'],INK,INK),(d['declined'],ACC,ACCT))):
            x0=x+j*(bw+4); y0=base-round(v/mx*h); c.d.rectangle((x0,y0,x0+bw,base),fill=col)
            big=y in (2025,); f=sans(110 if big else 60,700)
            if big or y in (2006,2009,2018,2024): c.text(x0+bw/2+(-14 if j==0 and not big else 14 if not big else 0),y0-18,str(v),f,tc,'ms')
        if y in (2006,2010,2015,2020,2025): c.text(min(max(x+bw+2,M+88),W-M-88),base+88,str(y),sans(76,600),INK2,'ms')
    c.d.rectangle((M,base,W-M,base+4),fill=INK2); c.y=base+110
def draw():
    from look import Card,serif,sans,INK,INK2,MUTED,ACC,ACCT,LINE,SOFT,M,W
    from PIL import Image
    R=rows(); c=Card(3900); c.kicker('Federal Office of Research Integrity'); c.y+=60
    c.para('Misconduct was found. Washington declined 82 times and made 2 findings.',serif(212,680),INK,lh=1.08); c.y+=45
    c.para('Research misconduct cases closed in 2025. Every year the office has published by outcome, 2006 to 2025.',sans(82,400),INK2,lh=1.3); c.y+=130
    x=M; f=sans(80,600)
    for col,tc,t in ((ACC,ACCT,'Declined, though an institution found misconduct'),(INK,INK,'Federal finding')):
        c.d.rectangle((x,c.y-58,x+58,c.y),fill=col); c.text(x+84,c.y-2,t,f,tc); c.y+=112
    c.y-=290; bars(c,R,1010); c.rule(50); c.claim('Post with 767,000 views, December 24, 2026','“AI discovers that 90% of cancer research is fake money laundering”','FALSE',qs=106)
    c.y+=20; c.para('The AI that screened 2.6 million cancer papers flagged 10%. Of the American ones, 2%.',sans(92,700),INK,lh=1.28); c.y+=30
    c.para('Sources: ORI case closures 2006 to 2021, annual reports 2022 to 2025 (2022 and 2023 are fiscal years); BMJ, January 2026. A flag is not proof.',sans(72,400),MUTED,lh=1.32)
    assert c.y<c.h-60,c.y; c.im=c.im.crop((0,0,W,c.y+110)); c.h=c.y+110; assert c.h<=1.25*W,c.h; c.im.save(H+'/cards/card.png',optimize=True)
    # second form: the page itself
    p=Image.open(H+'/build/report_2025_page4.png').convert('RGB'); s=p.width/935
    a=p.crop((int(92*s),int(616*s),int(845*s),int(872*s))); b=p.crop((int(92*s),int(1046*s),int(845*s),int(1108*s)))
    c=Card(3900); c.kicker('Annual report 2025, page 4'); c.y+=60
    c.para('The report says it itself: 82 declined, 2 findings.',serif(230,680),INK,lh=1.08); c.y+=90
    w=W-2*M-120; A=a.resize((w,round(a.height*w/a.width)),Image.LANCZOS)
    c.d.rectangle((M,c.y,W-M,c.y+A.height+120),fill=SOFT); c.im.paste(A,(M+60,c.y+60)); k=w/753; ox,oy=M+60,c.y+60
    for cx in (486,612): c.d.ellipse((ox+(cx-92-34)*k,oy+(859-616-19)*k,ox+(cx-92+34)*k,oy+(859-616+19)*k),outline=ACC,width=14)
    c.y+=A.height+120; c.y+=60; c.para('What “decline to pursue” means, in the footnote:',sans(84,600),MUTED)
    c.y+=30; c.para('“a case in which an institution found that research misconduct occurred … but during its oversight review, ORI determined that a separate ORI finding of research misconduct was not warranted and/or the institutional administrative actions were sufficient”',serif(116,560),INK,lh=1.2); c.rule(60)
    c.y+=20; c.para('It doesn’t say which universities, or which papers.',sans(104,700),ACCT); c.y+=20
    c.para('Source: Office of Research Integrity (ORI), U.S. Department of Health and Human Services, Annual Report 2025. Circles are ours.',sans(72,400),MUTED,lh=1.32)
    c.im=c.im.crop((0,0,W,c.y+110)); assert c.y+110<=1.25*W,c.y; c.im.save(H+'/cards/card_the_page.png',optimize=True)
if __name__=='__main__':
    if '--check' in sys.argv: check()
    else:
        open(H+'/tables/outcomes_2006_2025.tsv','w').write(table(rows()))
        if '--retractions' in sys.argv: open(H+'/tables/retractions_by_year.tsv','w').write(retr(sys.argv[sys.argv.index('--retractions')+1])[0])
        draw()
