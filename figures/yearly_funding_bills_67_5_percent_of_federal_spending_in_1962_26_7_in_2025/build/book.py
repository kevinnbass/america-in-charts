"""Reads an .xlsx workbook of the Office of Management and Budget with Python 3 alone: read(path) -> {'A1': text or number}."""
import xml.etree.ElementTree as ET, zipfile
def read(path):
    with zipfile.ZipFile(path) as z:
        words = [''.join(t.text or '' for t in s.iter() if t.tag.endswith('}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
        out = {}
        for c in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter():
            if not c.tag.endswith('}c'): continue
            v = next((x.text for x in c if x.tag.endswith('}v')), None); kind = c.get('t', 'n')
            if kind == 'inlineStr': out[c.get('r')] = ''.join(t.text or '' for t in c.iter() if t.tag.endswith('}t'))
            elif v is not None: out[c.get('r')] = words[int(v)] if kind == 's' else v if kind == 'str' else float(v)
        return out
