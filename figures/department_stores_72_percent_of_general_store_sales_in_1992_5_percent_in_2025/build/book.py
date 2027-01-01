"""Reads an .xlsx workbook with Python alone: {sheet: {cell: text as stored}}."""
import zipfile
from xml.etree import ElementTree as ET
def read(path):
    with zipfile.ZipFile(path) as z:
        xml = lambda m: ET.fromstring(z.read(m)); txt = lambda n: ''.join(t.text or '' for t in n.iterfind('.//{*}t')); out = {}
        shared = [txt(n) for n in xml('xl/sharedStrings.xml')]
        rel = {n.get('Id'): n.get('Target') for n in xml('xl/_rels/workbook.xml.rels')}
        for s in xml('xl/workbook.xml').iterfind('.//{*}sheet'):
            t = rel[next(v for k, v in s.items() if k.endswith('}id'))]; c = out[s.get('name')] = {}
            for n in xml(t.lstrip('/') if t.startswith('/') else 'xl/' + t).iterfind('.//{*}c'):
                v = n.findtext('{*}v')
                if n.get('t') == 'inlineStr': v = txt(n)
                if v is not None: c[n.get('r')] = shared[int(v)] if n.get('t') == 's' else v
    return out
