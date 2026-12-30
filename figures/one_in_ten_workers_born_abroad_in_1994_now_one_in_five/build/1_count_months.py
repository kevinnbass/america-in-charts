"""1_count_months.py FOLDER OUT.tsv [PROCESSES]
Counts employed people 16 and older by state and birthplace in every monthly Current Population Survey file in FOLDER.
The files are the Census Bureau's fixed-width public files (jan94pub.dat.gz ... nov26pub.dat.gz); addresses and sha256 in ../sources.tsv.
Columns (the same in every record layout from 1994 to 2026): state 93-94, age 122-123, type of person 161-162 (2 = adult civilian),
citizenship 172-173 (1-3 native, 4-5 foreign born), labor force 180-181 (1-2 employed),
weight 846-855 (the composite weight BLS uses for its published numbers, since 1998) or 613-622 (final weight, before 1998)."""
import gzip,io,os,re,sys,zipfile
from collections import defaultdict
from multiprocessing import Pool
M='jan feb mar apr may jun jul aug sep oct nov dec'.split()
def read(p):
    raw=open(p,'rb').read()
    if raw[:2]==b'PK':  # jan24pub.dat.gz is a zip archive under a gz name
        z=zipfile.ZipFile(io.BytesIO(raw)); return z.read(max(z.infolist(),key=lambda i:i.file_size))
    return gzip.decompress(raw)
def month(p):
    m=re.match(r'([a-z]{3})(\d\d)pub',os.path.basename(p)); y=int(m[2]); y+=1900 if y>=90 else 2000
    comp=y>=1998; a,b=(845,855) if comp else (612,622); w=defaultdict(int)
    for l in read(p).split(b'\n'):
        if l[160:162].strip()!=b'2' or int(l[121:123] or 0)<16: continue
        c=int(l[171:173]); e=int(l[179:181]); v=int(l[a:b])
        w[int(l[92:94]),'foreign' if c>=4 else 'native','employed' if e<=2 else 'not']+=v
    return f'{y}-{M.index(m[1])+1:02d}',w
if __name__=='__main__':
    d,out=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 1
    seen={}
    for f in sorted(os.listdir(d)):
        if re.match(r'[a-z]{3}\d\dpub.*gz$',f): seen.setdefault(f[:5],os.path.join(d,f))
    with Pool(n) as P: R=sorted(P.map(month,seen.values(),chunksize=4))
    with open(out,'w') as o:
        o.write('month\tstate_fips\tnative_employed\tnative_not_employed\tforeign_employed\tforeign_not_employed\n')
        for t,w in R:
            for s in sorted({k[0] for k in w}):
                o.write('\t'.join([t,str(s)]+[f'{w[s,n,e]/1e4:.0f}' for n in('native','foreign') for e in('employed','not')])+'\n')
    print(len(R),'months',R[0][0],R[-1][0])
