"""How outlines.json.gz was made (Python 3 and numpy): run it in a folder that holds the two unpacked Census Bureau border files co99_d90 (1990) and cb_2024_us_county_5m (2024). Albers map, points on a grid of 2 km, Alaska 5 km, small islands left out."""
import gzip, json, math, struct
import numpy as np
def dbf(b):
    n,hl,rl=struct.unpack('<IHH',b[4:12]);F=[];o=32;pos=1
    while b[o]!=13: nm=b[o:o+11].split(b'\0')[0].decode();L=b[o+16];F.append((nm,pos,L));pos+=L;o+=32
    return [{nm:b[hl+i*rl+a:hl+i*rl+a+L].decode('latin1').strip() for nm,a,L in F} for i in range(n)]
def shp(b):
    o=100;R=[]
    while o<len(b):
        L=struct.unpack('>i',b[o+4:o+8])[0]*2;c=b[o+8:o+8+L];o+=8+L
        if struct.unpack('<i',c[:4])[0]!=5:R.append([]);continue
        a,n=struct.unpack('<ii',c[36:44]);q=list(struct.unpack(f'<{a}i',c[44:44+4*a]))+[n];x=np.frombuffer(c[44+4*a:44+4*a+16*n],'<f8').reshape(-1,2);R.append([x[q[i]:q[i+1]] for i in range(a)])
    return R
def albers(x,la1,la2,la0,lo0):
    r=np.radians;lo=x[:,0].copy();lo[lo>0]-=360 if lo0<-140 else 0
    n=(math.sin(r(la1))+math.sin(r(la2)))/2;C=math.cos(r(la1))**2+2*n*math.sin(r(la1));p=np.sqrt(C-2*n*np.sin(r(x[:,1])))/n;p0=math.sqrt(C-2*n*math.sin(r(la0)))/n;t=n*r(lo-lo0)
    return np.c_[p*np.sin(t),-(p0-p*np.cos(t))]*6371
def proj(st,x):
    if st=='02':return 'AK',albers(x,55,65,50,-154)
    if st=='15':return 'HI',albers(x,8,18,13,-157)
    return 'US',albers(x,29.5,45.5,37.5,-96)
def area(p):return .5*abs(np.dot(p[:,0],np.roll(p[:,1],1))-np.dot(p[:,1],np.roll(p[:,0],1)))
out={}
for tag,d,key in(('1990','co99_d90',lambda r:(r['ST'].zfill(2),r['CO'].zfill(3))),('2024','cb_2024_us_county_5m',lambda r:(r['STATEFP'],r['COUNTYFP']))):
    C={}
    for r,ps in zip(dbf(open(d+'.dbf','rb').read()),shp(open(d+'.shp','rb').read())):
        s,c=key(r)
        if s in('72','60','66','69','78') or c=='000' or not ps:continue
        for p in ps:
            if s=='15' and p[:,0].min()<-161:continue
            g,q=proj(s,p);f={'US':2,'AK':5,'HI':2}[g];q=np.round(q/f)*f # 2 km grid
            keep=np.r_[True,(np.diff(q,axis=0)!=0).any(1)];q=q[keep]
            if len(q)<4 or area(q)<(40 if g=='US' else 400 if g=='AK' else 20):
                if C.get(s+c) or len(q)<4:continue
            C.setdefault(s+c,[g]).append(q.astype(int).tolist())
    out[tag]=C;print(tag,len(C),sum(len(p) for v in C.values() for p in v[1:]))
with gzip.open('outlines.json.gz','wt') as f:json.dump(out,f,separators=(',',':'))
