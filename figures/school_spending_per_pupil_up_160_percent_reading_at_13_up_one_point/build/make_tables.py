"""python3 make_tables.py          writes ../tables/*.tsv from the saved sources
python3 make_tables.py --check  recomputes them, compares, and counts every headline number a second way (exit 1 on a fault)"""
import json,os,re,sys,html
from html.parser import HTMLParser
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'sources'); T=os.path.join(H,'..','tables')
class P(HTMLParser):
    def __init__(s): super().__init__(); s.rows=[]; s.c=None; s.sup=0
    def handle_starttag(s,t,a):
        if t=='tr': s.rows.append([])
        if t in('td','th') and s.rows: s.c=''; s.rows[-1].append('')
        if t=='sup': s.sup+=1
    def handle_endtag(s,t):
        if t in('td','th') and s.c is not None and s.rows and s.rows[-1]: s.rows[-1][-1]=' '.join(s.c.split()); s.c=None
        if t=='sup': s.sup=max(0,s.sup-1)
    def handle_data(s,d):
        if s.c is not None and not s.sup: s.c+=d
def rows(f):
    p=P(); p.feed(open(os.path.join(S,f),encoding='utf-8',errors='replace').read()); return [[c for c in r if c] for r in p.rows if any(r)]
def num(x):
    try: return float(x.replace('$','').replace(',',''))
    except ValueError: return None
def api(f): return json.load(open(os.path.join(S,f)))['result']
def spending():
    """school year end -> (current per pupil in fall enrollment: unadjusted, constant 2024-25; total constant)"""
    o={}
    for r in rows('dt25_236.55.html'):
        m=re.fullmatch(r'(\d{4})-(\d{2}|\d{4})',r[0])
        if m and len(r)>=10: o[int(m.group(1))+1]=(num(r[6]),num(r[8]),num(r[7]))
    return o
def ltt(sub,age):
    """original format to 1999, revised format from 2004 on, as NCES prints the trend"""
    return {x['year']:x['value'] for x in api(f'ltt_{sub}_{age}.json') if (x['sample']=='R1' and x['year']<2004) or x['sample']=='R3'}
def staff():
    o={}; part=0
    for r in rows('dt23_213.10.html'):
        if r[0] in('Number','Percentage distribution','Pupils per staff member'): part=r[0]
        if len(r)>10 and part in('Number','Pupils per staff member'):
            k=o.setdefault(r[0],{}); k[part]=num(r[1]); k[part+' teachers']=num(r[6])
    return o
def pay():
    return {int(r[0][:4])+1:(num(r[1]),num(r[4]),num(r[6])) for r in rows('dt22_211.50.html') if re.match(r'\d{4}-\d',r[0]) and len(r)>=7}
def states():
    sp={re.sub(r'[ .]+$','',r[0]):num(r[2]) for r in rows('dt25_236.75.html') if len(r)>10 and num(r[2])}
    sc={}
    for s in('reading','math'):
        for g in(4,8):
            for x in api(f'states_{s}_{g}.json'):
                if x['stattype'].startswith('MN'): sc.setdefault(x['jurisLabel'],{})[(s,g)]=x['value']
    return sorted(((n,sp[n],*[sc[n][k] for k in(('reading',4),('math',4),('reading',8),('math',8))]) for n in sc if n in sp),key=lambda r:-r[1])
def corr(a,b):
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**.5
def tables():
    sp=spending(); L={(s,a):ltt(s,a) for s in('reading','math') for a in(9,13,17)}; out={}
    ys=sorted(y for y in sp if y>=1970)
    out['spending_per_pupil.tsv']=[['school_year_ending','current_unadjusted','current_2024_25_dollars','total_2024_25_dollars']]+[[y,*map(int,sp[y])] for y in ys]
    yy=sorted(set().union(*[set(v) for v in L.values()]))
    out['naep_long_term_trend.tsv']=[['year']+[f'{s}_{a}' for s,a in L]]+[[y]+[f'{L[k][y]:.2f}' if y in L[k] else '' for k in L] for y in yy]
    out['money_and_reading_at_13.tsv']=[['year','current_spending_per_pupil_2024_25_dollars','reading_score_13']]+[[y,int(sp[y][1]) if y in sp else 'not yet published',round(L['reading',13][y])] for y in sorted(L['reading',13])]
    st=staff(); out['staff.tsv']=[['year','staff','teachers','pupils_per_staff_member','pupils_per_teacher']]+[[k,int(v['Number']),int(v['Number teachers']),v['Pupils per staff member'],v['Pupils per staff member teachers']] for k,v in st.items() if 'Pupils per staff member' in v]
    out['teacher_pay.tsv']=[['school_year_ending','salary_unadjusted','salary_2021_22_dollars']]+[[y,int(a),int(c)] for y,(a,b,c) in pay().items()]
    out['states.tsv']=[['state','current_spending_per_pupil_2022_23','reading_4_2024','math_4_2024','reading_8_2024','math_8_2024']]+[[r[0],int(r[1]),*[f'{v:.1f}' for v in r[2:]]] for r in states()]
    return {k:'\n'.join('\t'.join(map(str,r)) for r in v)+'\n' for k,v in out.items()}
def check():
    bad=0
    def ok(n,c,info=''):
        nonlocal bad; bad+=not c; print('OK   ' if c else 'FAULT',n,info)
    t=tables()
    for k,v in t.items(): ok('table '+k,os.path.exists(os.path.join(T,k)) and open(os.path.join(T,k)).read()==v)
    sp=spending(); r13=ltt('reading',13); a,b=sp[1971][1],sp[2023][1]
    ok('spending 6,741 to 17,553',(a,b)==(6741,17553)); ok('up 160 percent, 2.6 times',round((b/a-1)*100)==160 and round(b/a,1)==2.6,f'{b/a:.4f}'); ok('10,812 dollars more',b-a==10812)
    ok('total spending tells the same',round(sp[2023][2]/sp[1971][2],1)==2.6,f'{sp[2023][2]/sp[1971][2]:.3f}')
    ok('reading at 13: 255 to 256',(round(r13[1971]),round(r13[2025]))==(255,256),f'{r13[1971]:.2f} {r13[2025]:.2f}')
    for f in('sig_ltt_reading_13','sig_ltt_reading_17','sig_main_reading_4','sig_main_reading_8','sig_main_reading_12','sig_main_math_8'):
        x=api(f+'.json')[0]; print('     NAEP test',f,x['focalYear'],round(x['focalValue'],1),x['targetYear'],round(x['targetValue'],1),x['sig'])
    ok('NAEP test 1971 against 2025: EQUAL',api('sig_ltt_reading_13.json')[0]['sig']=='EQUAL')
    page=' '.join(html.unescape(open(os.path.join(S,'ltt2025_reading.html'),encoding='utf-8').read().replace('\\u0026','&')).split())
    ok('NCES sentence on 1971',re.search(r'In comparison to 1971, the 2025 reading score was higher for 13-year-old students at the 90th percentile, but not significantly different on average',page) is not None)
    # second ways
    old=[r for r in rows('dt23_221.85.html') if r[0]=='All students']; o13=old[1]; ok('second table (Digest 221.85): 255 in 1971, 256 in 2023',(o13[1],o13[-2])==('255','256'),str(o13[-2:]))
    p=pay(); defl_a=p[1971][2]/p[1971][0]; defl_b=(sp[1971][1]/sp[1971][0])/(sp[2022][1]/sp[2022][0]); ok('price index of another table agrees',abs(defl_a/defl_b-1)<.002,f'{defl_a:.4f} {defl_b:.4f}')
    import zipfile,xml.etree.ElementTree as E
    N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'; z=zipfile.ZipFile(os.path.join(S,'elsec24_sumtables.xlsx'))
    ss=[''.join(q.text or '' for q in si.iter(N+'t')) for si in E.fromstring(z.read('xl/sharedStrings.xml'))]
    def us(sheet):
        for r in E.fromstring(z.read(sheet)).iter(N+'row'):
            v=[(ss[int(c.find(N+'v').text)] if c.get('t')=='s' else c.find(N+'v').text) for c in r.iter(N+'c') if c.find(N+'v') is not None]
            if v and v[0].strip().startswith('United States') and len(v)==12: yield v
    c=[v for n in z.namelist() if n.startswith('xl/worksheets/sheet') for v in us(n) if num(v[1]) and 17000<num(v[1])<18000 and num(v[3]) and 16000<num(v[3])<17000]
    ok('Census counts 2022-23 within 1 percent of NCES',c and abs(num(c[0][3])/sp[2023][0]-1)<.01,f'{num(c[0][3]):.0f} against {sp[2023][0]:.0f}; 2023-24: {num(c[0][1]):.0f}, up {num(c[0][2]):.1f} percent before inflation')
    st=staff(); A,B=st['1969-70'],st['Fall 2022']; ok('pupils per staff member 13.6 to 7.3',(A['Pupils per staff member'],B['Pupils per staff member'])==(13.6,7.3)); ok('staff up 102 percent',round((B['Number']/A['Number']-1)*100)==102)
    e={int(r[0]):num(r[5]) for r in rows('dt22_208.20.html') if re.fullmatch(r'\d{4}',r[0]) and len(r)>8}; ok('own division, staff by enrollment of another table',abs(e[2022]*1000/B['Number']-7.3)<.1,f"{e[2022]*1000/B['Number']:.2f} in 2022")
    ok('teacher pay 65,798 to 66,397, up 1 percent',(p[1971][2],p[2022][2])==(65798,66397) and round((p[2022][2]/p[1971][2]-1)*100)==1)
    w0,w1=sp[1971][0]/p[1971][1],sp[2020][0]/p[2020][1]; print(f'     spending per pupil as a share of the average wage: {w0:.3f} in 1970-71, {w1:.3f} in 2019-20, times {w1/w0:.2f}')
    print(f'     since 1987-88: {sp[2023][1]/sp[1988][1]-1:+.1%}; since 1991-92: {sp[2023][1]/sp[1992][1]-1:+.1%}; since 2011-12: {sp[2023][1]/sp[2012][1]-1:+.1%}')
    print('     every start year: '+', '.join(f'{y} {r13[2025]-r13[y]:+.1f}' for y in sorted(r13)))
    R=states(); ok('51 states',len(R)==51); print('     states, spending against score, correlation: '+', '.join(f'{n} {corr([r[1] for r in R],[r[i] for r in R]):+.2f}' for n,i in(('reading 4',2),('math 4',3),('reading 8',4),('math 8',5))))
    NY,MS=[next(r for r in R if r[0]==n) for n in('New York','Mississippi')]; ok('New York spends 2.4 times Mississippi',round(NY[1]/MS[1],1)==2.4,f'{NY[1]:.0f} {MS[1]:.0f}')
    g=[(t,api(f'sig_ms_ny_{t}.json')[0]) for t in('reading_4','math_4','reading_8','math_8')]; ok('New York significantly ahead of Mississippi in none of four tests',all(x['focalJurisdiction']=='MS' and x['sig']!='LOWER' for t,x in g),', '.join(f"{t} MS {x['focalValue']:.0f} NY {x['targetValue']:.0f} {x['sig']}" for t,x in g))
    d=[r for r in rows('dt23_204.30.html') if r[0]=='All disabilities'][2]; ok('pupils in special education 8.3 to 15.2 percent',(d[1],d[-1])==('8.3','15.2'),f'the added pupils alone would have to cost {(b-a)/((num(d[-1])-num(d[1]))/100):,.0f} dollars each')
    mix=.84*263+.15*242+.01*270; print(f'     2025 group scores at the 1971 mix of pupils: about {mix:.0f}')
    print('check:','clean' if not bad else f'{bad} faults'); return 1 if bad else 0
if __name__=='__main__':
    if '--check' in sys.argv: sys.exit(check())
    for k,v in tables().items(): open(os.path.join(T,k),'w').write(v); print(k,v.count('\n')-1)
