"""Which side does a committee without a party serve? By its own money: what it gave to, spent for or passed on to candidates and parties, all cycles 2004 to 2026 together. 90% or more to one side = that side."""
import zipfile,sys,collections,re,multiprocessing as mp,os,subprocess
FEC=sys.argv[1]; OUT=sys.argv[2]
D={'DEM','DFL','DNL'}
def master():
    cm={};cn={}
    for y in range(2004,2027,2):
        yy='%02d'%(y%100)
        for l in zipfile.ZipFile(f'{FEC}/cn{yy}.zip').read('cn.txt').decode('latin-1').splitlines(): p=l.split('|'); cn[p[0]]=p[2]
        for l in zipfile.ZipFile(f'{FEC}/cm{yy}.zip').read('cm.txt').decode('latin-1').splitlines():
            p=l.split('|'); cm[p[0]]=(cn.get(p[14]) or p[10],p[1])
    s=lambda q:'D' if q in D else 'R' if q=='REP' else ''
    return {k:s(v) for k,v in cn.items()},{k:s(v[0]) for k,v in cm.items()},{k:v[1] for k,v in cm.items()}
def one(a):
    k,yy=a; c=collections.Counter()
    f=subprocess.Popen(['unzip','-p',f'{FEC}/{k}{yy}.zip'],stdout=subprocess.PIPE)
    src=f.stdout
    if k=='oth': src=subprocess.Popen(['grep','-aE',r'\|(18[GKJH]|24[GKH])\|'],stdin=f.stdout,stdout=subprocess.PIPE,env={**os.environ,'LC_ALL':'C'}).stdout
    for l in src:
        p=l.decode('latin-1').split('|')
        try: a=float(p[14])
        except ValueError: continue
        if a<=0: continue
        t=p[5]
        if k=='pas2':
            q=CN.get(p[16],'')
            if not q: continue
            if t in('24A','24N'): c[p[0],'R' if q=='D' else 'D']+=a
            elif t in('24K','24Z','24C','24E','24F'): c[p[0],q]+=a
        elif t in('18G','18K','18J','18H'):
            q=CM.get(p[0],'')
            if q and p[15]: c[p[15],q]+=a
        elif t in('24G','24K','24H'):
            q=CM.get(p[15],'')
            if q: c[p[0],q]+=a
    return c
CN,CM,NAME=master()
if __name__=='__main__':
    T=collections.Counter()
    with mp.get_context('fork').Pool(8) as p:
        for c in p.imap_unordered(one,[(k,'%02d'%(y%100)) for k in('oth','pas2') for y in range(2026,2003,-2)]): T.update(c)
    HAND={'C00388876':('D','America Coming Together: raised to defeat George W. Bush in 2004'),'C00633404':('D','Stop Republicans: its name'),'C00401539':('D','Democratic Victory 2004: its name'),'C00230342':('D','21st Century Democrats: its name'),'C00630665':('D','Justice Democrats: its name'),'C00448498':('R','McCain Victory 2008: its candidate'),'C00778159':('R','Zinke for Congress: its candidate')}
    n=0
    with open(OUT,'w') as g:
        g.write('committee\tname\tside\tto_democrats\tto_republicans\tshare_of_side\n')
        for c in sorted({k[0] for k in T}|set(HAND)):
            if CM.get(c)!='' : continue
            d,r=T[c,'D'],T[c,'R']
            if c in HAND: g.write(f'{c}\t{NAME.get(c)}\t{HAND[c][0]}\t{d:.0f}\t{r:.0f}\tby hand: {HAND[c][1]}\n'); continue
            if d+r<1000: continue
            s=max(d,r)/(d+r)
            if s>=.9: g.write(f"{c}\t{NAME.get(c)}\t{'D' if d>r else 'R'}\t{d:.0f}\t{r:.0f}\t{s:.3f}\n"); n+=1
    print(n,'committees with a side')
