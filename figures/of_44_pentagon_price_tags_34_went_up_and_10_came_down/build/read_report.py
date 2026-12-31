"""read_report.py : reads the 72 "Program Performance" tables out of the saved text of GAO-08-467SP. Used by count.py --papers."""
import html
import re
FIELDS = (('total', 'Total program cost'), ('unit', 'Program unit cost'), ('quantity', 'Total quantities'))


def number(s):
    m = re.search(r'\d[\d,]*\.?\d*|\.\d+', s or '')
    return m.group(0).replace(',', '') if m else ''


def programs(path):
    t = html.unescape(re.sub(r'<[^>]*>', '', path.read_text(encoding='utf-8', errors='replace')))
    L = [x.strip() for x in t.split('\n')]
    start = next(i for i, x in enumerate(L) if x.startswith('Our assessments of the 72 weapon programs follow'))
    at = [i for i in range(start, len(L)) if L[i].startswith('Table: Program Performance')]
    out = []
    for i in at:
        end = next(j for j in range(i, len(L)) if L[j].startswith('[End of table]'))
        body = ' '.join(L[i:end])
        r = {}
        for k, label in FIELDS:
            m = re.search(label+r'(.*?)Percent change:\s*(-?[\d,.]+|NA|TBD)', body)
            s = m.group(1)
            a = re.search(r'As of:?\s*([\d/]+|NA)\s*[:;]\s*(\$?[\d,.]+|NA|TBD)', s)
            b = re.search(r'Latest,\s*([\d/]+)\s*:\s*(\$?[\d,.]+|NA|TBD)', s)
            r[k] = (a.group(1) if a else 'NA', number(a.group(2)) if a else '', b.group(1), number(b.group(2)), m.group(2).rstrip('.').replace(',', ''))
        out.append(r)
    return out
