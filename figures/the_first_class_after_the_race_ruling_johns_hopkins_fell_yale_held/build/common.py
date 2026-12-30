"""Reads the saved federal files. No numbers are typed in here."""
import csv, io, os, zipfile
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sources')
KEYS = ['total', 'black', 'asian', 'hispanic', 'white', 'unknown']
COLS = ['EFTOTLT', 'EFBKAAT', 'EFASIAT', 'EFHISPT', 'EFWHITT', 'EFUNKNT']
BAN = {'CA', 'MI', 'WA', 'FL', 'AZ', 'NE', 'NH', 'OK', 'ID'}      # public universities there could not use race before 2023
ACADEMY = {164155, 197036, 128328}                                 # Annapolis, West Point, Air Force: left open by the ruling (footnote 4)
SHORT = {'Columbia University in the City of New York': 'Columbia', 'Massachusetts Institute of Technology': 'MIT', 'Yale University': 'Yale',
  'Washington University in St Louis': 'WashU St. Louis', 'University of Pennsylvania': 'Penn', 'Tulane University of Louisiana': 'Tulane',
  'University of North Carolina at Chapel Hill': 'UNC Chapel Hill', 'Georgia Institute of Technology-Main Campus': 'Georgia Tech',
  'University of Virginia-Main Campus': 'Virginia', 'University of Southern California': 'USC', 'New York University': 'NYU',
  'University of Chicago': 'Chicago', 'University of Notre Dame': 'Notre Dame', 'Boston University': 'Boston University', 'Boston College': 'Boston College',
  'Colorado College': 'Colorado College', 'California Institute of Technology': 'Caltech', 'Carnegie Mellon University': 'Carnegie Mellon'}
def short(n):
    if n in SHORT: return SHORT[n]
    for w in (' University', ' College'):
        if n.endswith(w): n = n[:-len(w)]
    return n
def table(name, only=None):
    """all rows of the file in the zip (the final version, _rv, where there is one); only=(column, values) keeps just those rows"""
    z = zipfile.ZipFile(os.path.join(SRC, name)); ns = [n for n in z.namelist() if n.lower().endswith('.csv')]
    b = z.read(([n for n in ns if '_rv' in n.lower()] or ns)[0])
    t = b.decode('utf-8-sig', 'replace') if b[:3] == b'\xef\xbb\xbf' else b.decode('latin1')
    rd = csv.reader(io.StringIO(t)); h = [x.strip().upper() for x in next(rd)]
    if only: i, ok = h.index(only[0]), only[1]
    return [dict(zip(h, (x.strip() for x in r))) for r in rd if not only or r[i].strip() in ok]
def n(x): return int(float(x)) if x not in ('', '.', None) else 0
_c = {}
def freshmen(year):
    """unitid -> counts of first-time degree-seeking undergraduates, full-time (24) plus part-time (44)"""
    if year not in _c:
        d = {}
        for r in table(f'EF{year}A.zip', ('EFALEVEL', ('24', '44'))):
            a = d.setdefault(int(r['UNITID']), dict.fromkeys(KEYS, 0))
            for k, c in zip(KEYS, COLS): a[k] += n(r[c])
        _c[year] = d
    return _c[year]
def colleges():
    """the 50 four-year public or nonprofit colleges with the lowest admission rate in fall 2022 and 500 or more freshmen"""
    if 'top' not in _c:
        hd = {int(r['UNITID']): r for r in table('HD2024.zip')}; out = []
        for r in table('ADM2022.zip'):
            u = int(r['UNITID']); h = hd.get(u)
            if not h or h['ICLEVEL'] != '1' or h['CONTROL'] not in ('1', '2') or not n(r['APPLCN']): continue
            if freshmen(2022).get(u, {}).get('total', 0) < 500 or u not in freshmen(2024): continue
            out.append({'id': u, 'name': h['INSTNM'], 'state': h['STABBR'], 'public': h['CONTROL'] == '1', 'rate': n(r['ADMSSN']) / n(r['APPLCN'])})
        out.sort(key=lambda c: c['rate']); out = out[:50]
        for c in out: c['free'] = c['id'] not in ACADEMY and not (c['public'] and c['state'] in BAN)
        _c['top'] = out
    return _c['top']
def share(e, k): return 100 * e[k] / e['total']
def verdict(b, a):
    """b, a: counts before and after. Extra empty race boxes are first all counted as black students."""
    p, q = share(b, 'black'), share(a, 'black'); hi = q + max(0, share(a, 'unknown') - share(b, 'unknown'))
    return p, q, hi, 'fell' if hi <= .75 * p else 'held' if q >= .9 * p else 'between'
