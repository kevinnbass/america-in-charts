"""Reads an .xlsx with the standard library only: sheets(path) -> {sheet name: [row, ...]}, each row a list of str/float/None. only= reads one sheet."""
import re, zipfile
import xml.etree.ElementTree as ET
N = '{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'
def col(ref):
    n = 0
    for c in re.match(r'[A-Z]+', ref).group(0): n = n * 26 + ord(c) - 64
    return n - 1
def sheets(path, only=None):
    z = zipfile.ZipFile(path)
    ss = []
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')).iter(N + 'si'):
            ph = {id(t) for r in si.iter(N + 'rPh') for t in r.iter(N + 't')}
            ss.append(''.join(t.text or '' for t in si.iter(N + 't') if id(t) not in ph))
    rel = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
    out = {}
    for s in ET.fromstring(z.read('xl/workbook.xml')).iter(N + 'sheet'):
        if only and s.get('name') != only: continue
        t = rel[s.get(R)].lstrip('/'); t = t if t.startswith('xl/') else 'xl/' + t
        rows = []
        for r in ET.fromstring(z.read(t)).iter(N + 'row'):
            row = []
            for i, c in enumerate(r.iter(N + 'c')):
                k = col(c.get('r')) if c.get('r') else i
                while len(row) <= k: row.append(None)
                v = c.find(N + 'v'); ty = c.get('t')
                if ty == 'inlineStr': row[k] = ''.join(x.text or '' for x in c.iter(N + 't'))
                elif v is None or v.text is None: pass
                elif ty == 's': row[k] = ss[int(v.text)]
                elif ty in ('str', 'e'): row[k] = v.text
                else: row[k] = float(v.text)
            rows.append(row)
        out[s.get('name')] = rows
    return out
