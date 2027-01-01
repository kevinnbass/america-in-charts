"""python3 build/read_monthly_files.py FOLDER : counts boys and girls 16 to 19 with a job in the Census files (jan94pub.dat.gz and so on) in FOLDER; prints year, month, sex, group, people and employed."""
import gzip,sys,re,os,zipfile
from multiprocessing import Pool
M='jan feb mar apr may jun jul aug sep oct nov dec'.split()
# fixed columns (1-based) of the Census record layouts, January 1994 on
def op(f):
    if open(f,'rb').read(2)==b'PK':
        z=zipfile.ZipFile(f); n=[i for i in z.infolist() if i.file_size>10**7]; assert len(n)==1,(f,n); return z.open(n[0])
    return gzip.open(f,'rb')
def one(f):
    b=os.path.basename(f); m=M.index(b[:3])+1; yy=int(b[3:5]); y=1900+yy if yy>50 else 2000+yy
    d={}
    with op(f) as h:
        for x in h:
            try:a=int(x[121:123])
            except ValueError: continue
            if not 16<=a<=19 or x[160:162].strip()!=b'2': continue
            try:e=int(x[179:181]);s=int(x[128:130])
            except ValueError: continue
            if e<1: continue
            w=int(x[612:622]or 0); c=x[845:855].strip(); c=int(c) if c else -1
            sc=x[574:576].strip(); lv=x[578:580].strip()
            g='not' if sc!=b'1' else('hs' if lv==b'1' else 'col')
            for k in('a',('b' if a<18 else 'c'),g):
                v=d.setdefault((s,k),[0]*6); v[0]+=w;v[1]+=w*(e in(1,2));v[2]+=w*(e in(3,4));v[3]+=max(c,0);v[4]+=max(c,0)*(e in(1,2));v[5]+=1
    return [(y,m,s,k,*[round(z/1e7,3) for z in v[:5]],v[5]) for (s,k),v in sorted(d.items())]
if __name__=='__main__':
    import glob
    fs=sorted(glob.glob(os.path.join(sys.argv[1],'*pub.dat.gz')))
    with Pool(4) as p, sys.stdout as o:
        o.write('year\tmonth\tsex\tgroup\tpop_final\temp_final\tunemp_final\tpop_comp\temp_comp\tpersons\n')
        for r in p.imap_unordered(one,fs,4):
            for t in r:o.write('\t'.join(map(str,t))+'\n')
