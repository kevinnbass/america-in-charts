"""Draws CARD__v3.png from tables/media_matters_ten_years.tsv: python3 -IB build/card_v3/draw.py OUT.png"""
import csv,pathlib,functools,sys
from PIL import Image,ImageDraw,ImageFont
ROOT=pathlib.Path(__file__).resolve().parents[2]; R=list(csv.DictReader(open(ROOT/'tables/media_matters_ten_years.tsv',encoding='utf-8'),delimiter='\t'))
V=[(r['tax year'],int(r['donations, dollars'])) for r in R]; T=sum(v for _,v in V)
assert [y for y,_ in V]==[str(y) for y in range(2016,2026)] and T==169322072 and max(V,key=lambda a:a[1])==('2025',27284775),(V,T)
assert all('CORRECTING CONSERVATIVE MISINFORMATION' in r['the mission, exact words'] for r in R)
B=ROOT/'build/fonts'
@functools.lru_cache(None)
def font(n,s,w):
    f=ImageFont.truetype(str(B/n),s); nm=lambda a:(a['name'].decode() if isinstance(a['name'],bytes) else a['name']).lower()
    f.set_variation_by_axes([w if 'weight' in nm(a) else max(a['minimum'],min(a['maximum'],s)) for a in f.get_variation_axes()]); return f
I=Image.new('RGB',(3000,3000),'#faf9f5'); D=ImageDraw.Draw(I); L=[]
N,U='newsreader.woff2','inter.woff2'
S={'h':(N,196,650,'#141413'),'r':(N,196,650,'#9a3e20'),'s':(U,80,400,'#4a4843'),'v':(U,82,650,'#141413'),'V':(U,98,700,'#9a3e20'),'y':(U,76,400,'#4a4843'),'f':(U,68,400,'#77736a')}
def put(x,y,t,c,a='ls'):
    n,z,w,col=S[c]; f=font(n,z,w); D.text((x,y),t,font=f,fill=col,anchor=a); L.append((t,)+D.textbbox((x,y),t,font=f,anchor=a)); return x+f.getlength(t)
put(135,265,'Donors gave Media Matters','h'); x=put(135,480,'$169 million','r'); put(x,480,' in ten years.','h')
put(135,640,'Its mission, on all ten tax returns:','s'); put(135,745,'"correcting conservative misinformation"','s')
base=2560; H=1500; mx=V[-1][1]; W=2730/10; g=36
for i,(y,v) in enumerate(V):
    x0=135+i*W+g/2; h=v/mx*H; last=y=='2025'
    D.rectangle([round(x0),round(base-h),round(x0+W-g),base],fill='#c96442' if last else '#d9a58f')
    put(x0+(W-g)/2,base-h-28,f'${v/1e6:.1f}','V' if last else 'v','ms'); put(x0+(W-g)/2,base+95,y,'y','ms')
D.rectangle([135,base,2865,base+5],fill='#141413')
put(135,2780,'Donations in millions of dollars. IRS Form 990, Media Matters for America, a 501(c)(3).','f')
put(135,2870,"Not counted: $1.1 million in government grants in 2021.",'f')
bad=[t for t in L if t[3]>2880 or t[1]<120]+[(a[0],d[0]) for i,a in enumerate(L) for d in L[i+1:] if min(a[3],d[3])-max(a[1],d[1])>4 and min(a[4],d[4])-max(a[2],d[2])>4]
print('layout problems:',bad); print(V,T); I.save(sys.argv[1])
