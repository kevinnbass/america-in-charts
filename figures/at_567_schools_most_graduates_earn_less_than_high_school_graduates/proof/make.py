#!/usr/bin/env python3
"""make.py            reads src/ (files of the Education Department and the Census Bureau), writes tables/*.tsv and ../CARD.png
make.py --check    counts everything again and compares it with the tables, the text and the card that lie here; counts the schools a second way; its controls must fail
The check of the numbers needs only Python 3. The card needs Pillow. No network."""
import csv, io, lzma, os, sqlite3, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
BAR = 35678
SCHOOLS = os.path.join(HERE, 'src', 'Most-Recent-Cohorts-Institution.csv.xz')        # the Department's file, whole
FIELDS = os.path.join(HERE, 'src', 'awards_by_field.csv.xz')        # made by cut_fields.py
CENSUS = os.path.join(HERE, 'src', 'acs5y2024_b20004_us_row.dat')
def num(x):
    try: return float(x)
    except ValueError: return None
KEEP = ('UNITID', 'OPEID6', 'INSTNM', 'STABBR', 'MAIN', 'PREDDEG', 'CONTROL', 'UGDS', 'UGDS_WOMEN', 'PCTPELL', 'EARN_THR_NAT', 'MD_EARN_WNE_5YR', 'COUNT_NWNE_5YR') + tuple(f'{a}_{y}YR' for y in (1, 5, 7) for a in ('GT_THRESHOLD', 'COUNT_WNE'))
def read():
    """every campus that is open and takes part in federal student aid, and every field's awards"""
    with lzma.open(SCHOOLS, 'rt', encoding='utf-8-sig', newline='') as f:
        c = csv.reader(f); h = next(c); at = [h.index(k) for k in KEEP]; o, p = h.index('OPEFLAG'), h.index('CURROPER'); campuses = [dict(zip(KEEP, [r[i] for i in at])) for r in c if r[o] == '1' and r[p] == '1']
    with lzma.open(FIELDS, 'rt', encoding='utf-8', newline='') as f: fields = [(r['UNITID'], r['OPEID6'].zfill(6), r['CIPCODE'].zfill(4), int((num(r['IPEDSCOUNT1']) or 0) + (num(r['IPEDSCOUNT2']) or 0))) for r in csv.DictReader(f)]
    return campuses, fields
def load(campuses, fields):
    """One row for each school (6-digit federal aid number): open, takes part in federal student aid, and has a published count of graduates 5 years on."""
    best = {}; aw = {}
    for r in campuses:
        assert num(r['EARN_THR_NAT']) == BAR
        k = (r['MAIN'] != '1', -(num(r['UGDS']) or 0), int(r['UNITID']))            # the main campus speaks for the school
        if r['OPEID6'] not in best or k < best[r['OPEID6']][0]: best[r['OPEID6']] = (k, r)
    for _, o, cip, a in fields: t = aw.setdefault(o, [0, 0]); t[0] += a; t[1] += a * (cip == '1204')            # CIP 12.04: cosmetology and related personal grooming
    out = []
    for o, (_, r) in best.items():
        a = aw.get(o.zfill(6), (0, 0))
        g, c = num(r['GT_THRESHOLD_5YR']), num(r['COUNT_WNE_5YR'])
        if g is None or not c: continue
        out.append(dict(opeid6=o, unitid=r['UNITID'], school=r['INSTNM'], state=r['STABBR'], kind={'1': 'certificates', '2': '2-year degrees', '3': '4-year degrees', '4': 'graduate'}.get(r['PREDDEG'], ''),
                        control={'1': 'public', '2': 'nonprofit', '3': 'for-profit'}[r['CONTROL']], beauty=int(a[0] > 0 and 2 * a[1] >= a[0]), above=int(g), graduates=int(c), share=g / c, median=num(r['MD_EARN_WNE_5YR']), below=int(2 * g < c)))
    return sorted(out, key=lambda x: (x['share'], x['opeid6']))
def census():
    h, u = [l.rstrip('\n').split('|') for l in open(CENSUS)][:2]; r = dict(zip(h, u)); return int(r['B20004_E003']), int(r['B20004_E015'])
def tables(D, campuses, out):
    os.makedirs(out, exist_ok=True)
    def put(name, head, rows):
        with open(os.path.join(out, name), 'w') as f:
            f.write('\t'.join(head) + '\n'); [f.write('\t'.join('' if c is None else str(c) for c in r) + '\n') for r in rows]
    H = ['opeid6', 'unitid', 'school', 'state', 'kind', 'control', 'beauty', 'above', 'graduates', 'share', 'median', 'below']
    put('1_every_school.tsv', H, [[round(d[h], 4) if h == 'share' else (int(d[h]) if h == 'median' and d[h] else d[h]) for h in H] for d in D])
    G = [('all schools', lambda d: 1), ('beauty schools', lambda d: d['beauty']), ('all other schools', lambda d: not d['beauty'])]
    G += [('mostly ' + k, lambda d, k=k: d['kind'] == k) for k in ('certificates', '2-year degrees', '4-year degrees')] + [(k, lambda d, k=k: d['control'] == k) for k in ('public', 'nonprofit', 'for-profit')]
    G += [('Puerto Rico', lambda d: d['state'] == 'PR')]
    put('2_counts.tsv', ['group', 'schools', 'most_graduates_earn_less', 'percent', 'graduates_in_the_count'], [(n, len(x), sum(d['below'] for d in x), round(100 * sum(d['below'] for d in x) / len(x), 1), sum(d['graduates'] for d in x)) for n, f in G for x in [[d for d in D if f(d)]]])
    med = lambda t, x: sum(1 for d in x if d['median'] is not None and d['median'] < t); B = [d for d in D if d['beauty']]
    put('3_other_bars.tsv', ['bar_dollars', 'what', 'schools_with_median_pay_below', 'beauty_schools_with_median_pay_below'],
        [(t, w, med(t, D), med(t, B)) for t, w in ((census()[0], 'Census B20004, all 25 and older with only high school, 2020-2024'), (35678, "the Department's own bar, ages 25 to 34"), (33035, "the Department's bar, if 8 percent of pay were hidden tips"), (census()[1], 'Census B20004, women 25 and older with only high school, 2020-2024'), (30000, 'round number'), (28000, 'round number'))])
    put('4_other_cut_lines.tsv', ['share_earning_more_is_under', 'schools', 'beauty_schools'], [(c, sum(d['share'] < c for d in D), sum(d['share'] < c for d in B)) for c in (.5, .45, .4, .35, .3)])
    S = {}; [S.setdefault(r['OPEID6'], []).append(r) for r in campuses]; low = {d['opeid6'] for d in D if d['below']}
    def years(y, idle=False):
        n = lo = 0
        for v in S.values():
            g, c, w = next(((num(r[f'GT_THRESHOLD_{y}YR']), num(r[f'COUNT_WNE_{y}YR']), num(r['COUNT_NWNE_5YR']) or 0) for r in v if num(r[f'GT_THRESHOLD_{y}YR']) is not None and num(r[f'COUNT_WNE_{y}YR'])), (None, 0, 0))
            if g is not None: n += 1; lo += 2 * g < c + (w if idle else 0)
        return n, lo
    W = [(num(r['UGDS']), num(r['UGDS_WOMEN'])) for o in {d['opeid6'] for d in D if d['beauty']} for r in S[o] if num(r['UGDS']) and num(r['UGDS_WOMEN']) is not None]
    put('5_other_counts.tsv', ['what', 'counted', 'of_these'], [('most graduates earn less, 1 year after graduating (graduates of 2020-21 and 2021-22)', *years(1)), ('most graduates earn less, 5 years after (graduates of 2016-17 and 2017-18)', *years(5)), ('most graduates earn less, 7 years after (graduates of 2014-15 and 2015-16)', *years(7)),
        ('5 years after, graduates without a job counted as below the bar', *years(5, True)), ('exactly half earn more, 5 years after; counted as more', len(D), sum(2 * d['above'] == d['graduates'] for d in D)),
        ('schools where most earn less, that have undergraduates with a Pell grant in the newest year', len(low), sum(any((num(r['PCTPELL']) or 0) > 0 for r in S[o]) for o in low)), ('schools where most earn less, outside Puerto Rico', len(low), sum(d['below'] and d['state'] != 'PR' for d in D)),
        ('undergraduates at the beauty schools (all campuses with a published share), and how many of them are women', round(sum(u for u, _ in W)), round(sum(sorted(u * w for u, w in W))))])
    X = [d for d in D if d['median'] is not None and d['graduates'] >= 300]
    put('6_which_bar_fits.tsv', ['bar_dollars', 'schools_with_300_or_more_graduates', 'median_pay_and_published_count_disagree'], [(b, len(X), sum((d['median'] < b) != (d['below'] == 1) for d in X)) for b in [*range(33600, 35601, 200), BAR]])

C = dict(paper='#faf9f5', ink='#141413', ink2='#4a4843', muted='#77736a', line='#e1dcd0', panel='#eeebe2', acc='#c96442', acct='#9a3e20', grey='#b9b4a6')
SS = 2; WID = 3000; MX = 135
class Card:
    def __init__(s, h):
        from PIL import Image, ImageDraw, ImageFont
        s.F = ImageFont; s.h = h; s.im = Image.new('RGB', (WID * SS, h * SS), C['paper']); s.d = ImageDraw.Draw(s.im); s.I = Image; s.c = {}
    def font(s, size, w=400, serif=False):
        k = (size, w, serif)
        if k not in s.c:
            f = s.F.truetype(os.path.join(HERE, 'fonts', 'newsreader.woff2' if serif else 'inter.woff2'), size * SS); f.set_variation_by_axes([w, 72] if serif else [32, w]); s.c[k] = f
        return s.c[k]
    def w(s, t, size, w=400, serif=False): return s.d.textlength(t, font=s.font(size, w, serif)) / SS
    def text(s, x, y, t, size, w=400, col='ink', serif=False, a='ls'):
        s.d.text((x * SS, y * SS), t, font=s.font(size, w, serif), fill=C.get(col, col), anchor=a)
        x0 = x - (s.w(t, size, w, serif) * {'l': 0, 'm': .5, 'r': 1}[a[0]]); assert x0 >= 60 and x0 + s.w(t, size, w, serif) <= WID - 60, ('off the card', t); assert size >= 70, ('too small', t)
    def rect(s, x0, y0, x1, y1, col): s.d.rectangle([x0 * SS, y0 * SS, x1 * SS - 1, y1 * SS - 1], fill=C.get(col, col))
    def dot(s, x, y, r, col): s.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=C.get(col, col))
    def head(s, kicker, lines, size=200):
        while max(s.w(l, size, 650, True) for l in lines) > WID - 2 * MX: size -= 2
        x = MX
        for ch in kicker.upper(): s.text(x, 178, ch, 70, 600, 'muted') if ch != ' ' else None; x += s.w(ch, 70, 600) + 9
        s.rect(MX, 232, WID - MX, 236, 'line'); y = 270
        for l in lines: y += round(size * 1.06); s.text(MX, y, l, size, 650, serif=True)
        return y
    def foot(s, bold, src):
        y = s.h - 92 - 92 * len(src) - 92 + 60; s.rect(MX, y - 110, WID - MX, y - 106, 'line'); s.text(MX, y, bold, 74, 600, 'ink2')
        for l in src: y += 92; s.text(MX, y, l, 70, 400, 'muted')
    def save(s, path): s.im.resize((WID, s.h), s.I.LANCZOS).save(path, optimize=True)
SRC = ['Graduates who had federal aid and have a job. 2022 and 2023 pay in 2024 dollars.', 'Source: U.S. Department of Education, College Scorecard, November 2026.']
n0 = lambda v: f'{v:,}'
def swarm(k, D, base, val, lo, hi, step, per, r, red):
    """a pile of dots, one a school; returns the top of the pile"""
    L, R = MX, WID - MX; wbin = (R - L) * step / (hi - lo); pitch = wbin / (per + .35); piles = {}
    for d in D: piles.setdefault(min(int((val(d) - lo) / step + 1e-9), int(round((hi - lo) / step)) - 1), []).append(d)
    top = base
    for b, x in piles.items():
        for i, d in enumerate(x):
            cx = L + b * wbin + (i % per + .5) * pitch + .175 * pitch; cy = base - pitch * (i // per + .6); k.dot(cx, cy, r * pitch, 'acc' if red(d) else 'grey'); top = min(top, cy)
    assert sum(map(len, piles.values())) == len(D); return top
def main_card(D, path, split=True):
    lo = [d for d in D if d['below']]; B = [d for d in D if d['beauty']]; O = [d for d in D if not d['beauty']]; bl, ol = sum(d['below'] for d in B), sum(d['below'] for d in O); assert bl + ol == len(lo)
    k = Card(3600); b = k.head('Five years after graduating', [f'At {len(lo)} schools, most graduates earn', 'less than high school graduates'])
    k.text(MX, b + 125, 'Every dot is one school that takes federal student aid', 84, 400, 'ink2')
    H = WID / 2; y0 = b + 330
    k.text(H - 70, y0, 'Most earn LESS', 118, 700, 'acct', a='rs'); k.text(H + 70, y0, 'Most earn MORE', 118, 700, 'ink2')
    b1, b2 = y0 + 830, 3010
    k.rect(H - 4, y0 - 110, H + 4, b2, 'ink')
    val = lambda d: d['share']
    for X, base in ((B, b1), (O, b2)):
        swarm(k, X, base, val, 0, 1, .025, 4, .42, lambda d: d['below']); k.rect(MX, base + 6, WID - MX, base + 11, 'muted')
    k.text(MX, y0 + 200, 'Beauty schools', 104, 700); k.text(MX, y0 + 385, n0(bl), 190, 700, 'acct'); k.text(MX + k.w(n0(bl), 190, 700) + 30, y0 + 385, f'of {len(B)}', 104, 600, 'ink2')
    t = b1 + 230; k.text(MX, t, 'All other schools', 104, 700); k.text(MX, t + 185, n0(ol), 190, 700, 'acct'); k.text(MX + k.w(n0(ol), 190, 700) + 30, t + 185, f'of {n0(len(O))}', 104, 600, 'ink2')
    k.text(MX, b2 + 100, '0%', 78, 500, 'ink2'); k.text(WID - MX, b2 + 100, '100%', 78, 500, 'ink2', a='rs'); k.text(H, b2 + 100, 'Share of graduates who earn more', 78, 500, 'ink2', a='ms')
    k.foot('The bar: median pay of workers 25 to 34 with only high school.', SRC); k.save(path)
TABLES = ['1_every_school.tsv', '2_counts.tsv', '3_other_bars.tsv', '4_other_cut_lines.tsv', '5_other_counts.tsv', '6_which_bar_fits.tsv']
def second(campuses, fields):
    """the same count in SQL: one row a school by grouping, no order of campuses. Beauty school: by all campuses together, and by the main campus alone"""
    q = sqlite3.connect(':memory:'); q.execute('create table c(o, u, main, g, w)'); q.execute('create table f(u, o, cip, a)')
    q.executemany('insert into c values(?,?,?,?,?)', [(r['OPEID6'].zfill(6), r['UNITID'], int(r['MAIN']), num(r['GT_THRESHOLD_5YR']), num(r['COUNT_WNE_5YR'])) for r in campuses]); q.executemany('insert into f values(?,?,?,?)', fields)
    s = "with s as (select o, max(g) g, max(w) w from c group by o having max(g) is not null and max(w) > 0 and max(g) = min(g) and max(w) = min(w)), b as (select o from f group by o having sum(a) > 0 and 2 * sum(case cip when '1204' then a else 0 end) >= sum(a)) select count(*), sum(g / w < .5), sum(o in (select o from b)), sum(g / w < .5 and o in (select o from b)) from s"
    return q.execute(s).fetchone()
def check():
    campuses, fields = read(); D = load(campuses, fields); t = tempfile.mkdtemp(); tables(D, campuses, t); bad = []; root = os.path.dirname(HERE); rd = lambda *p: open(os.path.join(*p), 'rb').read()
    bad += [f'table {n}' for n in TABLES if rd(t, n) != rd(HERE, 'tables', n)]
    n, lo, b, bl = len(D), sum(d['below'] for d in D), sum(d['beauty'] for d in D), sum(d['below'] and d['beauty'] for d in D)
    if (n, lo, b, bl) != second(campuses, fields): bad.append('second count')
    # the printed numbers of text and card
    says = lambda t: f'At {lo} American schools' in t and f'\n{bl} of them are beauty schools.' in t and f'All {lo} take' in t
    text = rd(root, 'out', '1_TEXT__post_this.txt').decode()
    if not says(text): bad.append('text')
    if (lo, bl, b, lo - bl, n - b) != (567, 391, 448, 176, 3273): bad.append('card')
    # controls: each must fail
    name = {d['school']: d['below'] for d in D}
    if name['Empire Beauty School-Queens'] != 1 or name['Harvard University'] != 0: bad.append('control: known schools')
    if says(text.replace(str(bl), str(bl + 1))) or says(text.replace(str(lo), str(lo - 1))): bad.append('control: a changed number in the text passes')
    if second([r for r in campuses if r['OPEID6'] != D[0]['opeid6']], fields) == (n, lo, b, bl): bad.append('control: a missing school passes')
    print(f'{n} schools, {lo} below; beauty schools {b}, {bl} below; all others {n - b}, {lo - bl} below; second count the same: {"second count" not in bad}')
    try: from PIL import Image, ImageChops
    except ImportError: print('the card was not drawn again: Pillow is missing')
    else:
        p = os.path.join(t, 'CARD.png'); main_card(D, p); same = lambda a: ImageChops.difference(Image.open(p).convert('RGB'), Image.open(a).convert('RGB')).getbbox() is None
        if not same(os.path.join(root, 'CARD.png')): bad.append('card, drawn again (another version of Pillow can draw letters a little differently)')
    print('ALL THE SAME' if not bad else 'DIFFERENT: ' + ', '.join(bad)); return bool(bad)
if __name__ == '__main__':
    if sys.argv[1:] == ['--check']: sys.exit(check())
    if sys.argv[1:]: sys.exit(__doc__)
    campuses, fields = read(); D = load(campuses, fields); tables(D, campuses, os.path.join(HERE, 'tables')); main_card(D, os.path.join(os.path.dirname(HERE), 'CARD.png')); print('built')
