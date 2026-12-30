"""Reads a sheet of an .xlsx with nothing but the standard library."""
import re,zipfile,xml.etree.ElementTree as E
N='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def rows(p,sheet='xl/worksheets/sheet1.xml'):
    z=zipfile.ZipFile(p); ss=[''.join(t.text or '' for t in si.iter(N+'t')) for si in E.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
    for r in E.fromstring(z.read(sheet)).iter(N+'row'):
        d={}
        for c in r.iter(N+'c'):
            v=c.find(N+'v')
            if v is not None: d[re.match('[A-Z]+',c.get('r')).group(0)]=ss[int(v.text)] if c.get('t')=='s' else v.text
        yield int(r.get('r')),d
