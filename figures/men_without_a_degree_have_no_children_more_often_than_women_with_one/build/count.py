#!/usr/bin/env python3
"""Men without a degree have no children more often than women with one: makes the tables from the saved survey rows.
  python3 build/count.py                   writes tables/*.tsv
  python3 build/count.py --check           makes the tables again and compares them, and looks for the passages of sentences_with_numbers.txt in README.md, LIMITS.md and ALT.txt
  python3 build/count.py --papers FOLDER   cuts people_40_49.tsv.gz and gss_40_49.tsv.gz again from the raw Census and NORC files, compares them (needs numpy)
A row of people_40_49.tsv.gz is one person of 40 to 49 in one survey: file, year asked, age, sex (1 man, 2 woman), bachelor's degree (1 yes),
never married (1 yes), children born or fathered (-1 = left out: no number, or a man coded 7 in the 1984 file), weight."""
import csv, gzip, io, math, os, re, sys, zipfile
from collections import defaultdict
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); B, T = os.path.join(ROOT, 'build'), os.path.join(ROOT, 'tables')
PERIODS = [('1986-88', (1984, 1985, 1986, 1987, 1988)), ('1990-93', (1990, 1991, 1992, 1993)), ('1996', (1996,)), ('2001-04', (2001, 2004)), ('2009', (2008,)),
           ('2014', (2014,)), ('2018-19', (2018, 2019)), ('2020-22', (2020, 2021, 2022)), ('2023-25', (2023, 2024, 2025))]
ASKED = {1984: 1986, 1985: 1986, 2008: 2009}                                 # the panel's name and the year of its interviews differ
GROUPS = [('men_without_a_degree', 1, 0), ('women_with_a_degree', 2, 1), ('men_with_a_degree', 1, 1), ('women_without_a_degree', 2, 0)]
CLUSTER = 1.15                                                               # standard errors are raised by this factor for the clustered sample

def load(name):
    with gzip.open(os.path.join(B, name), 'rt') as f: next(f); return [tuple(float(x) if '.' in x else int(x) for x in l.split('\t')) for l in f]

class Count:
    def __init__(s):
        s.c = defaultdict(lambda: [0, 0., 0., 0.])                           # file, sex, degree, never married, age 40-44 or 45-49 -> people, weight, weight without children, weight squared
        s.miss = defaultdict(lambda: [0., 0.])
        for y, _, a, x, g, n, k, w in load('people_40_49.tsv.gz'):
            m = s.miss[y, x, g, n, a > 44]; m[1] += w
            if k < 0: m[0] += w; continue
            c = s.c[y, x, g, n, a > 44]; c[0] += 1; c[1] += w; c[2] += w * (k == 0); c[3] += w * w
    def one(s, y, x, g, ages=(False,), nm=(0, 1)):
        q = [s.c[y, x, g, n, o] for n in nm for o in ages]; n, w, z, w2 = (sum(v[i] for v in q) for i in range(4)); p = z / w
        return n, 100 * p, 1e4 * p * (1 - p) * w2 / w ** 2
    def period(s, ys, x, g, ages=(False,), nm=(0, 1)):
        """each survey counts the same; returns people, percent without children, standard error"""
        r = [s.one(y, x, g, ages, nm) for y in ys]; return sum(v[0] for v in r), sum(v[1] for v in r) / len(r), CLUSTER * math.sqrt(sum(v[2] for v in r)) / len(r)
    def never(s, ys, x, g, ages=(False,)):
        f = lambda y, n: sum(s.c[y, x, g, n, o][1] for o in ages); return sum(100 * f(y, 1) / (f(y, 0) + f(y, 1)) for y in ys) / len(ys)
    def left_out(s, ys, x, g):
        return sum(100 * sum(s.miss[y, x, g, k, False][0] for k in (0, 1)) / sum(s.miss[y, x, g, k, False][1] for k in (0, 1)) for y in ys) / len(ys)
    def filled(s, ys, x, g, how):
        """the people left out: filled by marriage, or all counted as no children"""
        r = []
        for y in ys:
            t = sum(s.miss[y, x, g, n, False][1] for n in (0, 1)); v = 0
            for n in (0, 1):
                m, w = s.miss[y, x, g, n, False]; c = s.c[y, x, g, n, False]
                v += w / t * c[2] / c[1] if how == 'marriage' else (c[2] + m) / t
            r.append(100 * v)
        return sum(r) / len(r)

JUNE = {}
def june():
    """published tables of the June survey: women 40 to 44 by schooling, thousands and percent childless -> with and without a bachelor's degree"""
    out = []
    for r in csv.DictReader(open(os.path.join(B, 'june_survey_women_40_44.tsv')), delimiter='\t'):
        v = {k: float(r[k]) for k in r if k != 'year'}; f = lambda L: sum(v[k + '_thousand'] * v[k + '_percent'] for k in L) / sum(v[k + '_thousand'] for k in L)
        out.append([r['year'], f"{f(('bachelor', 'graduate')):.1f}", f"{f(('no_diploma', 'high_school', 'some_college', 'associate')):.1f}"])
    return out
def gss():
    out = []
    R = load('gss_40_49.tsv.gz')
    for a, b in ((1972, 1987), (1988, 1993), (1994, 1999), (2000, 2010), (2012, 2016), (2018, 2024)):
        row = [f'{a} to {b}']
        for _, x, g in GROUPS[:2]:
            q = [(k, w) for y, _, s, d, k, w in R if a <= y <= b and s == x and d == g]; t = sum(w for _, w in q); p = sum(w for k, w in q if k == 0) / t; w2 = sum(w * w for _, w in q)
            row += [f'{100 * p:.1f}', f'{100 * CLUSTER * math.sqrt(p * (1 - p) * w2) / t:.1f}', len(q)]
        out.append(row)
    return out

def tables(c):
    t = {}; f = lambda v: f'{v:.1f}'; H = [f'{n}_{k}' for n, _, _ in GROUPS for k in ('percent', 'standard_error', 'people_asked')]
    row = lambda ys, ages: [z for _, x, g in GROUPS for n, p, e in [c.period(ys, x, g, ages)] for z in (f(p), f(e), n)]
    t['1_no_children_by_period.tsv'] = [['age', 'years', 'survey_files'] + H] + [[l, n, ' '.join(map(str, ys))] + row(ys, ages) for l, ages in (('40 to 44', (False,)), ('45 to 49', (True,)), ('40 to 49', (False, True))) for n, ys in PERIODS]
    t['2_no_children_40_to_44_by_survey.tsv'] = [['survey_file', 'year_asked'] + H] + [[y, ASKED.get(y, y)] + row((y,), (False,)) for _, ys in PERIODS for y in ys]
    t['3_marriage_40_to_44.tsv'] = [['years'] + [f'{n}_{k}' for n, _, _ in GROUPS for k in ('percent_never_married', 'no_children_percent_of_never_married', 'no_children_percent_of_ever_married', 'no_children_standard_error_of_ever_married')]] + [
        [n] + [z for _, x, g in GROUPS for z in (f(c.never(ys, x, g)), f(c.period(ys, x, g, nm=(1,))[1]), f(c.period(ys, x, g, nm=(0,))[1]), f(c.period(ys, x, g, nm=(0,))[2]))] for n, ys in PERIODS]
    t['4_left_out_40_to_44.tsv'] = [['years', 'group', 'percent_left_out', 'left_out_filled_by_marriage', 'all_left_out_counted_as_no_children']] + [
        [n, g[0], f(c.left_out(ys, g[1], g[2])), f(c.filled(ys, g[1], g[2], 'marriage')), f(c.filled(ys, g[1], g[2], 'none'))] for n, ys in PERIODS for g in GROUPS[:2]]
    t['5_june_survey_women_40_to_44.tsv'] = [['year', 'women_with_a_degree_percent', 'women_without_a_degree_percent']] + june()
    t['6_general_social_survey_40_to_49.tsv'] = [['years'] + H[:6]] + gss()
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}

def facts(c):
    """the numbers for the passages in sentences_with_numbers.txt, counted here"""
    a, z = PERIODS[0][1], PERIODS[-1][1]; r = lambda v: f'{v:.0f}%'; g = {n: (x, d) for n, x, d in GROUPS}; m = g['men_without_a_degree']; w = g['women_with_a_degree']
    o = {f'{n}_{k}': r(c.period(ys, *g[n])[1]) for n in g for k, ys in (('first', a), ('level', PERIODS[3][1]), ('y2009', PERIODS[4][1]), ('y2018', PERIODS[6][1]), ('last', z))}
    o['never_first'], o['never_last'] = r(c.never(a, *m)), r(c.never(z, *m))
    o['married_men_no_degree_with_children'] = r(100 - c.period(z, *m, nm=(0,))[1]); o['married_men_degree_with_children'] = r(100 - c.period(z, *g['men_with_a_degree'], nm=(0,))[1])
    o['married_men_no_degree_error'] = f'{c.period(z, *m, nm=(0,))[2]:.1f}'; o['married_men_degree_error'] = f"{c.period(z, *g['men_with_a_degree'], nm=(0,))[2]:.1f}"
    b = PERIODS[1][1]; o['left_out_first'], o['left_out_second'], o['left_out_before_1996'] = f'{c.left_out(a, *m):.1f}%', f'{c.left_out(b, *m):.1f}%', r(c.left_out(a + b, *m))
    n0, e1, v1 = c.never(a, *m) / 100, c.period(z, *m, nm=(0,))[1], c.period(z, *m, nm=(1,))[1]; o['old_marriage_share'] = r(n0 * v1 + (1 - n0) * e1)
    o['june_marriage_share'] = r(.295 * v1 + .705 * e1); n1 = c.never(z, *m) / 100; o['one_in_five_unreported'] = r(n1 * v1 * .8 + (1 - n1) * e1)
    o['all_missing_first'] = r(c.filled(a, *m, 'none')); o['filled_first'] = r(c.filled(a, *m, 'marriage'))
    o['never_married_with_children_last'] = r(100 - v1); return o

def papers(folder):
    import numpy as np
    S = os.path.join(folder, 'sipp'); bad = 0
    # columns: first place and width, counted from 1
    old = dict(AGE=(2091, 2), SEX=(2095, 1), MS=(2100, 1), HI=(2149, 2), CO=(2151, 1), W=(2047, 10)); mid = dict(AGE=(43, 3), SEX=(46, 1), MS=(48, 1), HI=(55, 2), CO=(57, 1), W=(30, 12)); m92 = dict(AGE=(48, 3), SEX=(51, 1), MS=(53, 1), HI=(60, 2), CO=(62, 1), W=(35, 12))
    n96 = dict(AGE=(72, 2), SEX=(56, 1), MS=(74, 1), ED=(93, 2), W=(60, 10)); n04 = dict(AGE=(69, 2), SEX=(53, 1), MS=(71, 1), ED=(90, 2), W=(57, 10))
    L = {1984: ('t8', dict(old, F=(6118, 2), M=(6120, 2))), 1985: ('t4', dict(old, F=(6337, 2), M=(6339, 2))), 1986: ('t2', dict(old, F=(6804, 2), M=(6806, 2))), 1987: ('t2', dict(old, F=(6184, 2), M=(6186, 2))),   # 1987: 32 places before the dictionary's own
         1988: ('t2', dict(AGE=(2130, 2), SEX=(2134, 1), MS=(2139, 1), HI=(2194, 2), CO=(2196, 1), W=(2085, 10), F=(6816, 2), M=(6818, 2))),
         1990: ('tm', dict(mid, F=(1298, 2), M=(1300, 2))), 1991: ('tm', dict(mid, F=(1303, 2), M=(1305, 2))), 1992: ('tm', dict(m92, F=(994, 2), M=(996, 2))), 1993: ('tm', dict(m92, F=(994, 2), M=(996, 2))),
         1996: ('tm', dict(n96, F=(675, 2), M=(681, 2))), 2001: ('tm', dict(n96, F=(480, 2), M=(486, 2))), 2004: ('tm', dict(n04, F=(447, 2), M=(453, 2))), 2008: ('tm', dict(n04, F=(447, 2), M=(453, 2)))}
    out = ['survey_file\tyear_asked\tage\tsex\tdegree\tnever_married\tchildren\tweight']
    for y, (s, pos) in L.items():
        z = zipfile.ZipFile(f'{S}/sipp_{y}{s}.zip'); raw = z.read(z.infolist()[0]); n = raw.index(b'\n') + 1
        for i in range(0, len(raw) - n + 1, n):
            l = raw[i:i + n]; g = lambda k: int(l[pos[k][0] - 1:pos[k][0] - 1 + pos[k][1]].strip() or -9)
            a = g('AGE')
            if not 40 <= a <= 49: continue
            w = g('W') / 1e4; x = g('SEX')
            if w <= 0 or x not in (1, 2): continue
            k = g('F' if x == 1 else 'M')
            if y < 1996: k = 0 if k == -3 else k if 0 < k < 90 else -1; d = g('HI') > 24 or (g('HI') == 24 and g('CO') == 1)
            else: d = g('ED') >= 44
            if y == 1984 and x == 1 and k == 7: k = -1                       # left out: we suspect that some missing answers were coded 7 in this file
            out.append(f"{y}\t{ASKED.get(y, y)}\t{a}\t{x}\t{int(d)}\t{int(g('MS') == 6)}\t{max(k, -1)}\t{w:.2f}")
    for y in (2014, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025):
        with gzip.open(f'{S}/sipp_{y}_december_rows_cut.txt.gz', 'rt') as f:
            h = next(f).strip().upper().split('|'); I = {k: h.index(k) for k in ('TAGE', 'ESEX', 'EEDUC', 'EMS', 'TCEB', 'WPFINWGT')}
            for l in f:
                v = l.rstrip('\r\n').split('|'); g = lambda k: int(v[I[k]] or -1); a = g('TAGE'); w = float(v[I['WPFINWGT']] or 0)
                if 40 <= a <= 49 and w > 0: out.append(f"{y}\t{y}\t{a}\t{g('ESEX')}\t{int(g('EEDUC') >= 43)}\t{int(g('EMS') == 6)}\t{g('TCEB')}\t{w:.2f}")
    new = {'people_40_49.tsv.gz': '\n'.join(out) + '\n'}
    # the General Social Survey: one Stata file
    import struct, tempfile
    z = zipfile.ZipFile(os.path.join(folder, 'gss_1972_2024_stata.zip')); name = next(n for n in z.namelist() if n.endswith('.dta'))
    with tempfile.TemporaryDirectory() as tmp:
        p = z.extract(name, tmp); f = open(p, 'rb'); buf = f.read(60_000_000); i = buf.index(b'<K>') + 3; K = struct.unpack('<H', buf[i:i + 2])[0]; i = buf.index(b'<N>') + 3; N = struct.unpack('<Q', buf[i:i + 8])[0]
        i = buf.index(b'<map>') + 5; mp = struct.unpack('<14Q', buf[i:i + 112]); ty = np.frombuffer(buf[mp[2] + 16:mp[2] + 16 + 2 * K], '<u2').tolist(); nm = [buf[mp[3] + 10 + k * 129:mp[3] + 10 + (k + 1) * 129].split(b'\0')[0].decode() for k in range(K)]
        D = {65526: '<f8', 65527: '<f4', 65528: '<i4', 65529: '<i2', 65530: 'i1'}; a = np.memmap(p, dtype=np.dtype([(n, D.get(t, f'S{t}' if t <= 2045 else 'V8')) for n, t in zip(nm, ty)]), mode='r', offset=mp[9] + 6, shape=(N,))
        c = {k: np.array(a[k]) for k in ('year', 'age', 'sex', 'degree', 'childs', 'wtssps')}; del a
    q = (c['age'] >= 40) & (c['age'] <= 49) & (c['childs'] >= 0) & (c['childs'] <= 8) & (c['degree'] >= 0) & (c['degree'] <= 4) & (c['sex'] <= 2) & (c['wtssps'] > 0) & (c['wtssps'] < 1e30)
    new['gss_40_49.tsv.gz'] = 'year\tage\tsex\tdegree\tchildren\tweight\n' + ''.join(f'{y}\t{g}\t{s}\t{int(d >= 3)}\t{k}\t{w:.6f}\n' for y, g, s, d, k, w in zip(*(c[k][q] for k in ('year', 'age', 'sex', 'degree', 'childs', 'wtssps'))))
    for n, x in new.items():
        p = os.path.join(B, n)
        if '--write' in sys.argv:
            with open(p, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g: g.write(x.encode())
        same = os.path.exists(p) and gzip.open(p, 'rt').read() == x; bad += not same; print('OK  ' if same else 'BAD ', n, x.count('\n') - 1, 'rows cut again from the raw files')
    return bad

def check():
    bad = 0; c = Count(); o = facts(c)
    def ok(what, good):
        nonlocal bad; bad += not good; print('OK  ' if good else 'BAD ', what)
    for n, x in tables(c).items(): p = os.path.join(T, n); ok('made again, same text: ' + n, os.path.exists(p) and open(p, encoding='utf-8').read() == x)
    for name in ('README.md', 'LIMITS.md', 'ALT.txt'):
        t = open(os.path.join(ROOT, name), encoding='utf-8').read(); want = [l for l in open(os.path.join(B, 'sentences_with_numbers.txt'), encoding='utf-8').read().split('\n') if l.startswith(name + '\t')]
        for l in want: s = l.split('\t')[1].format(**o); ok(f'{name}: {s[:90]}', s in t)
    print('CHECK OK' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    if '--papers' in sys.argv: sys.exit(1 if papers(sys.argv[sys.argv.index('--papers') + 1]) else 0)
    if '--check' in sys.argv: sys.exit(1 if check() else 0)
    if '--facts' in sys.argv: [print(k, v) for k, v in facts(Count()).items()]; sys.exit()
    os.makedirs(T, exist_ok=True)
    for n, x in tables(Count()).items(): open(os.path.join(T, n), 'w', encoding='utf-8').write(x)
