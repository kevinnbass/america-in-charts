import zipfile,sys
import xml.etree.ElementTree as ET
N={'t':'urn:oasis:names:tc:opendocument:xmlns:table:1.0','x':'urn:oasis:names:tc:opendocument:xmlns:text:1.0','o':'urn:oasis:names:tc:opendocument:xmlns:office:1.0'}
T='{%s}'%N['t'];X='{%s}'%N['x'];O='{%s}'%N['o']
def sheets(p):
    r=ET.fromstring(zipfile.ZipFile(p).read('content.xml'))
    for s in r.iter(T+'table'):
        rows=[]
        for row in s.iter(T+'table-row'):
            c=[]
            for e in row:
                if e.tag not in(T+'table-cell',T+'covered-table-cell'): continue
                n=int(e.get(T+'number-columns-repeated','1'))
                v=e.get(O+'value') or e.get(O+'date-value') or '\n'.join(''.join(q.itertext()) for q in e.findall(X+'p'))
                c+= [v]*min(n,60)
            while c and c[-1]=='': c.pop()
            k=int(row.get(T+'number-rows-repeated','1'))
            rows+=[c]*(k if c else min(k,1))
        yield s.get(T+'name'),rows
if __name__=='__main__':
    want=sys.argv[2:]
    for n,r in sheets(sys.argv[1]):
        if not want: print(n,len(r),(r[0] if r else '')); continue
        if any(w.lower() in n.lower() for w in want):
            print('=====',n)
            for c in r: print(' | '.join(c))
