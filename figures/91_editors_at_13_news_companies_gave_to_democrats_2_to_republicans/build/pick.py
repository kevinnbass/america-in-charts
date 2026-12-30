"""Step 1: from the raw lines of the federal files keep the gifts of people whose employer line is a news outlet. Writes gifts.tsv (has names: stays private)."""
import csv,sys,glob,os,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import rules
csv.field_size_limit(10**9)
W=sys.argv[1]
F='cycle cmte_id amndt_ind rpt_tp transaction_tp entity_tp name city state zip_code employer occupation transaction_dt transaction_amt other_id tran_id file_num memo_cd memo_text sub_id'.split()
MISS='added'
def lake(f,fix):
    for r in csv.reader(open(f,newline=''),delimiter='\t'):
        x=fix.get(r[19]) if 'base_' in f else None
        if x:
            if x[0]=='withdrawn': continue
            r[0]=x[1]
        yield r
def changes():
    fix={};add=[]
    for r in csv.reader(open(W+'/lake/changes.tsv',newline=''),delimiter='\t'):
        if r[1]=='missing': add.append([r[0]]+r[3:21]+[r[2]])
        else: fix[r[2]]=(r[1],r[0])
    return fix,add
def old(f):
    y=re.search(r'old_(\d+)',f).group(1)
    for l in open(f,encoding='latin-1'):
        p=l.rstrip('\n').split('|')
        if len(p)!=21: print('bad line',y,len(p),file=sys.stderr); continue
        yield [y,p[0],p[1],p[2]]+p[5:21]
def one(f):
    out=[];n=0;cache={}
    src=ADD if f==MISS else old(f) if 'old_' in f else lake(f,FIX)
    for r in src:
        n+=1;k=(r[10],r[11])
        if k not in cache:
            o=rules.outlet(*k);v=(o,rules.job(r[11]))
            if o is None and r[11]:   # employer and job in each other's place
                o2=rules.outlet(r[11],r[10]);j2=rules.job(r[10])
                if o2 and j2 and o2[0]!='Other papers and stations': v=(o2,j2)
            cache[k]=v
        o,j=cache[k]
        if o: out.append(r+[o[0],o[1],j or 'other'])
    return n,out
if __name__=='__main__':
    import multiprocessing as mp
    FIX,ADD=changes()
    files=[f'{W}/lake/old_{y}.psv' for y in range(2004,2013,2)]+sorted(glob.glob(W+'/lake/base_*.tsv'))+[MISS]+sorted(glob.glob(W+'/lake/y26_*.tsv'))
    seen=set();c=collections.Counter()
    with mp.get_context('fork').Pool(8) as p, open(W+'/gifts.tsv','w',newline='') as g:
        w=csv.writer(g,delimiter='\t');w.writerow(F+['outlet','side','job'])
        for n,out in p.imap(one,files):
            c['read']+=n
            for r in out:
                if r[19] in seen: c['twice']+=1; continue
                seen.add(r[19]);c['kept '+r[0]]+=1;w.writerow(r)
    print(sorted(c.items()))
