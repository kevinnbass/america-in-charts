# men and women at work, by industry, out of the public monthly files (January 2020 to 2026 layout)
import gzip,sys,os
from multiprocessing import Pool
def one(f):
    d={}
    with (gzip.open if open(f,"rb").read(2)==b"\x1f\x8b" else open)(f,'rb') as h:
        for x in h:
            try:a=int(x[121:123]);s=int(x[128:130]);e=int(x[179:181])
            except ValueError: continue
            if a<16 or x[160:162].strip()!=b'2': continue
            c=x[845:855].strip(); w=int(c) if c else 0
            mj=x[481:483].strip() or b'-1'   # PRMJIND1, main job
            for k in ('all','25to54' if 25<=a<=54 else None):
                if k:
                    v=d.setdefault((s,k),[0]*6); v[0]+=w
                    if e in(1,2): v[1]+=w; v[2]+=w*(mj==b'4'); v[3]+=w*(mj==b'1'); v[4]+=w*(mj==b'3'); v[5]+=1
    return os.path.basename(f)[:5],d
if __name__=='__main__':
    with Pool(6) as p:
        for b,d in p.imap(one,sys.argv[1:]):
            for k,v in sorted(d.items()): print(b,*k,*[round(z/1e7) for z in v[:5]],v[5],round(100*v[2]/v[1],2),sep='\t')
