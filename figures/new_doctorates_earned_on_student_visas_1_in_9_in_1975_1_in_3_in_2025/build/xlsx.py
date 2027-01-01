"""xlsx.py FILE [SHEETWORD] [MAXCOLS]: prints the cells of a workbook, tab separated, with the standard library only."""
import re,sys,zipfile
import xml.etree.ElementTree as ET
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def book(p):
    z=zipfile.ZipFile(p); names=z.namelist(); ss=[]
    if 'xl/sharedStrings.xml' in names:
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')): ss.append(''.join(t.text or '' for t in si.iter(N+'t')))
    wb=ET.fromstring(z.read('xl/workbook.xml')); rel={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out={}
    for s in wb.iter(N+'sheet'):
        t=rel[s.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]; t=t.lstrip('/'); t=t if t.startswith('xl/') else 'xl/'+t
        rows=[]
        for r in ET.fromstring(z.read(t)).iter(N+'row'):
            d={}
            for c in r:
                m=re.match(r'[A-Z]+',c.get('r') or '')
                if not m: continue
                k=0
                for ch in m[0]: k=k*26+ord(ch)-64
                v=c.find(N+'v'); x=v.text if v is not None else ''.join(q.text or '' for q in c.iter(N+'t'))
                if c.get('t')=='s' and v is not None: x=ss[int(x)]
                if x not in(None,''): d[k-1]=re.sub(r'\s+',' ',x).strip()
            if d: rows.append([d.get(i,'') for i in range(max(d)+1)])
        out[s.get('name')]=rows
    return out
if __name__=='__main__':
    w=sys.argv[2].lower() if len(sys.argv)>2 else ''; n=int(sys.argv[3]) if len(sys.argv)>3 else 40
    for k,rs in book(sys.argv[1]).items():
        if w and w not in k.lower(): print('SHEET',k); continue
        print('SHEET',k)
        for r in rs: print('\t'.join(r[:n]))
