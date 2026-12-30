#!/usr/bin/env python3
"""make.py            reads build/src, writes ../tables/*.tsv and ../CARD.png
make.py --check    makes tables and card again in a temporary folder and compares them with what lies here (tables byte for byte,
                   the card pixel for pixel), looks for every number of card, ALT.txt and README.md in the tables, then runs second_count.py
Needs Python 3 and Pillow. No network."""
import csv, filecmp, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
from xlsx_read import sheets
SRC = os.path.join(HERE, 'src', '')

# ---------------------------------------------------------------- reading the saved sources
def census(name):
    """{year: row}. Where the Bureau prints a year twice (old and new method) the newer method stands first and wins."""
    out = {}
    for r in list(sheets(SRC + name).values())[0]:
        m = re.match(r'(\d{4})\b', '' if not r or r[0] is None else str(r[0]))
        if m and len(r) > 6 and isinstance(r[2], float): out.setdefault(int(m[1]), r)
    return out
def tsv(name): return list(csv.DictReader(open(SRC + name), delimiter='\t'))
def load():
    e, i = census('p38ar.xlsx'), census('p36ar.xlsx')
    d = dict(man={y: int(r[3]) for y, r in e.items()}, woman={y: int(r[6]) for y, r in e.items()}, man_then={y: int(r[2]) for y, r in e.items()}, woman_then={y: int(r[5]) for y, r in e.items()},
             income={y: int(r[3]) for y, r in i.items()}, income_then={y: int(r[2]) for y, r in i.items()})
    d['to2025'] = e[1973][3] / e[1973][2]                       # 1973 dollars to 2025 dollars, the Bureau's own factor
    old = {r['schooling_1973']: int(r['median_income_1973']) for r in tsv('report_1975_men_full_time_1973.tsv')}
    new = {r['group']: r for r in tsv('asec_2026.tsv')}
    d['school'] = []
    for lab, a, b in (('Grade school', 'elementary school, 8 years or fewer', 'men 25+, elementary school, 8 years or fewer'), ('Some high school', 'high school, 1 to 3 years', 'men 25+, high school, no diploma'),
                      ('High school diploma', 'high school, 4 years', 'men 25+, high school diploma'), ('Some college', 'college, 1 to 3 years', 'men 25+, some college or 2-year degree'),
                      ('4 years of college', 'college, 4 years', "men 25+, bachelor's degree"), ('More than that', 'college, 5 years or more', "men 25+, more than a bachelor's degree")):
        x = old[a] * d['to2025']; y = int(new[b]['median_income_2025']); d['school'].append((lab, old[a], round(x), y, round(100 * (y / x - 1), 2)))
    p = {(r['index'], r['year']): float(r['value']) for r in tsv('price_indexes.tsv')}
    d['prices'] = [("Census Bureau's own (card and text)", d['man'][1973] / d['man_then'][1973], d['man'][1960] / d['man_then'][1960]),
                   ('CPI-U', p['CPI-U', '2025'] / p['CPI-U', '1973'], p['CPI-U', '2025'] / p['CPI-U', '1960'])]
    pce = p['PCE', '1975b'] / p['PCE', '1973b'] * p['PCE', '2025c'] / p['PCE', '1975c']; d['prices'].append(('PCE', pce, pce * p['PCE', '1973'] / p['PCE', '1960']))
    c = {(r['edition_and_table_of_the_economic_report'][:4], int(r['year'])): float(r['pce']) for r in tsv('pce_every_year.tsv')}  # three editions, joined in 1973 and in 1975
    now, j75 = c['2026', 2025], c['2026', 1975]; j73 = j75 * c['2012', 1973] / c['2012', 1975]
    d['pce'] = {y: now / (c['2026', y] if y >= 1975 else j75 * c['2012', y] / c['2012', 1975] if y > 1973 else j73 * c['2007', y] / c['2007', 1973]) for y in range(1960, 2026)}
    d['share'] = []; a73 = {r['schooling_1973']: int(r['men_with_income_thousands']) * float(r['percent_full_time_all_year']) / 100 for r in tsv('report_1975_men_with_income_1973.tsv')}
    for lab, a, b in (('High school diploma, nothing more', 'high school, 4 years', 'men 25+, high school diploma'), ('4 years of college or more', 'college, 4 years or more', 'men 25+, 4-year degree or more')):
        d['share'].append((lab, round(100 * a73[a] / a73['all, 25 and over'], 1), round(100 * int(new[b]['thousands']) / int(new['men 25+, all']['thousands']), 1)))
    q = {(r['series'], r['year']): float(r['value']) for r in tsv('output_and_pay_with_benefits.tsv')}; t = lambda s: q[s, '1975b'] / q[s, '1973'] * q[s, '2025'] / q[s, '1975']
    pay, out, cost = t('pay with benefits per hour'), t('output per hour'), t('price of output')
    d['hour'] = [('Average pay with benefits, consumer prices', round(t('pay with benefits per hour, consumer prices'), 2)), ('Average pay with benefits, prices of output', round(pay / cost, 2)), ('Output', round(out, 2))]
    return d
pct = lambda a, b: 100 * (b / a - 1)

# ---------------------------------------------------------------- tables
def tables(d, out):
    os.makedirs(out, exist_ok=True)
    def put(name, head, rows):
        with open(os.path.join(out, name), 'w') as f:
            f.write('\t'.join(head) + '\n'); [f.write('\t'.join('' if c is None else str(c) for c in r) + '\n') for r in rows]
    M, W = d['man'], d['woman']; ys = sorted(M); P = {y: d['man_then'][y] * d['pce'][y] for y in ys}
    put('1_pay_1960_2025.tsv', ['year', 'man_that_years_dollars', 'man_2025_dollars', 'woman_that_years_dollars', 'woman_2025_dollars', 'man_against_1973_percent', 'woman_against_1973_percent', 'man_2025_dollars_by_the_PCE', 'man_against_1973_percent_by_the_PCE'],
        [(y, d['man_then'][y], M[y], d['woman_then'][y], W[y], round(pct(M[1973], M[y]), 1), round(pct(W[1973], W[y]), 1), round(P[y], -1).__int__(), round(pct(P[1973], P[y]), 1)) for y in ys])
    put('2_men_by_schooling_1973_2025.tsv', ['schooling', 'median_income_1973_in_1973_dollars', 'median_income_1973_in_2025_dollars', 'median_income_2025', 'change_percent'], d['school'])
    m, w, hs, i = d['man_then'], d['woman_then'], d['school'][2], d['income_then']
    put('3_other_price_indexes.tsv', ['price_index', 'men_1960_to_1973_percent', 'men_1973_to_2025_percent', 'women_1973_to_2025_percent', 'men_high_school_diploma_1973_to_2025_percent'],
        [(n, round(pct(m[1960] * f60, m[1973] * f73), 1), round(pct(m[1973] * f73, m[2025]), 1), round(pct(w[1973] * f73, w[2025]), 1), round(pct(hs[1] * f73, hs[3]), 1)) for n, f73, f60 in d['prices']])
    put('4_every_start_year.tsv', ['break_year', 'men_1960_to_that_year_percent', 'men_that_year_to_2025_percent', 'years_after', 'men_next_13_years_percent', 'men_that_year_to_2025_percent_by_the_PCE'],
        [(y, round(pct(M[1960], M[y]), 1), round(pct(M[y], M[2025]), 1), 2025 - y, round(pct(M[y], M[y + 13]), 1) if y + 13 in M else None, round(pct(P[y], P[2025]), 1)) for y in ys if y < 2025])
    put('5_schooling_of_men_working_full_time.tsv', ['schooling', 'percent_of_men_1973', 'percent_of_men_2025'], d['share'])
    put('6_average_pay_with_benefits_and_output_per_hour.tsv', ['per_hour_nonfarm_business', 'times_1973_in_2025'], d['hour'])

# ---------------------------------------------------------------- the look: one table of colours and type
C = dict(paper='#faf9f5', ink='#141413', ink2='#4a4843', muted='#77736a', line='#e1dcd0', panel='#eeebe2', acc='#c96442', acct='#9a3e20')
SS = 2; WID = 3000; MX = 135
class Card:
    def __init__(s, h):
        from PIL import Image, ImageDraw, ImageFont
        s.F = ImageFont; s.h = h; s.im = Image.new('RGB', (WID * SS, h * SS), C['paper']); s.d = ImageDraw.Draw(s.im); s.I = Image; s.c = {}
    def font(s, size, w=400, serif=False):
        k = (size, w, serif)
        if k not in s.c:
            f = s.F.truetype(os.path.join(HERE, 'fonts', 'newsreader.woff2' if serif else 'inter.woff2'), size * SS)
            f.set_variation_by_axes([w, 72] if serif else [32, w]); s.c[k] = f
        return s.c[k]
    def w(s, t, size, w=400, serif=False): return s.d.textlength(t, font=s.font(size, w, serif)) / SS
    def text(s, x, y, t, size, w=400, col='ink', serif=False, a='ls'):
        s.d.text((x * SS, y * SS), t, font=s.font(size, w, serif), fill=C.get(col, col), anchor=a)
        x0 = x - (s.w(t, size, w, serif) * {'l': 0, 'm': .5, 'r': 1}[a[0]]); assert x0 >= 60 and x0 + s.w(t, size, w, serif) <= WID - 60, ('off the card', t)
        assert size >= 70, ('too small', t)
    def runs(s, x, y, parts, size):
        for t, w, col in parts: s.text(x, y, t, size, w, col); x += s.w(t, size, w)
    def rect(s, x0, y0, x1, y1, col): s.d.rectangle([x0 * SS, y0 * SS, x1 * SS - 1, y1 * SS - 1], fill=C.get(col, col))
    def path(s, pts, width, col):
        p = [(x * SS, y * SS) for x, y in pts]; s.d.line(p, fill=C.get(col, col), width=width * SS, joint='curve')
        for x, y in p: s.dot(x / SS, y / SS, width / 2, col)
    def dot(s, x, y, r, col): s.d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=C.get(col, col))
    def dash(s, x0, x1, y, col, on=26, off=20, width=6):
        x = x0
        while x < x1: s.rect(x, y - width / 2, min(x + on, x1), y + width / 2, col); x += on + off
    def head(s, kicker, lines, size=200):
        while max(s.w(l, size, 650, True) for l in lines) > WID - 2 * MX: size -= 2
        x = MX
        for ch in kicker.upper(): s.text(x, 178, ch, 78, 600, 'muted') if ch != ' ' else None; x += s.w(ch, 78, 600) + 9
        s.rect(MX, 232, WID - MX, 236, 'line'); y = 270
        for l in lines: y += round(size * 1.06); s.text(MX, y, l, size, 650, serif=True)
        return y
    def foot(s, bold, src):
        y = s.h - 120 - 106 * len(src); s.rect(MX, y - 170, WID - MX, y - 166, 'line'); s.text(MX, y - 14, bold, 104, 700)
        for l in src: y += 106; s.text(MX, y, l, 78, 400, 'ink2')
    def save(s, path): s.im.resize((WID, s.h), s.I.LANCZOS).save(path, optimize=True)

K = lambda v: f'${v:,}'
def card(d, path):
    M = d['man']; ys = sorted(M); k = Card(3600); b = k.head('Pay of men who work full time, 1960 to 2025', ['A man\u2019s pay rose 42% in 13 years.', 'Then 7% in 52.'])
    k.text(MX, b + 136, 'Median for a full year of work, before tax, without benefits, in 2025 dollars', 80, 400, 'ink2')
    L, R, T, B = MX, WID - MX, b + 735, 2885; st = (R - L) / len(ys); X = lambda y: L + st * (y - ys[0]); Y = lambda v: B - (B - T) * v / 76000
    for y in ys: k.rect(X(y) + 4, Y(M[y]), X(y) + st - 4, B, 'acc' if y <= 1973 else '#b9b4a6')
    k.rect(X(2025) + 4, Y(M[2025]), X(2025) + st - 4, B, 'ink')
    k.rect(L, B, R, B + 5, 'muted'); k.dash(X(1973), R, Y(M[1973]), 'ink', width=8)
    for y, a, x in ((1960, 'ls', L), (1973, 'ms', X(1973) + st / 2), (1990, 'ms', X(1990) + st / 2), (2010, 'ms', X(2010) + st / 2), (2025, 'rs', R)): k.text(x, B + 100, str(y), 78, 500, 'ink2', a=a)
    for x, al, big, yrs, usd, col, ct in ((L, 'ls', '+42%', '1960 to 1973', f'{K(M[1960])} to {K(M[1973])}', 'acct', 'ink2'), (R, 'rs', '+7%', '1973 to 2025', f'{K(M[1973])} to {K(M[2025])}', 'ink', 'ink2')):
        k.text(x, b + 420, big, 210, 700, col, a=al); k.text(x, b + 530, yrs, 84, 600, ct, a=al); k.text(x, b + 632, usd, 84, 400, ct, a=al)
    k.text(X(1975), Y(M[1973]) - 34, 'Level of 1973', 80, 600, 'ink')
    k.foot('With the PCE price index: +44%, then +14%.', ['Civilians only before 1989. 2025 dollars by the Census Bureau\u2019s own price index.', 'Source: U.S. Census Bureau, Current Population Survey, Table P-38.']); k.save(path)

def build(out):
    d = load(); tables(d, os.path.join(out, 'tables')); card(d, os.path.join(out, 'CARD.png')); return d
FILES = ['tables/' + n for n in ('1_pay_1960_2025.tsv', '2_men_by_schooling_1973_2025.tsv', '3_other_price_indexes.tsv', '4_every_start_year.tsv', '5_schooling_of_men_working_full_time.tsv', '6_average_pay_with_benefits_and_output_per_hour.tsv')]
def same_picture(a, b):
    from PIL import Image, ImageChops
    a, b = Image.open(a).convert('RGB'), Image.open(b).convert('RGB'); return a.size == b.size and ImageChops.difference(a, b).getbbox() is None
def words(d, root):
    """Every number of ALT.txt and README.md that comes from the tables, worked out again here. Returns what is missing."""
    M, W, P = d['man'], d['woman'], {y: d['man_then'][y] * d['pce'][y] for y in d['man']}; t = {f: open(os.path.join(root, f)).read() for f in ('ALT.txt', 'README.md')}; bad = []
    two = [K(M[1960]), K(M[1973]), K(M[2025]), f'{pct(M[1960], M[1973]):.0f}%', f'{pct(M[1973], M[2025]):.0f}%', f'{pct(P[1960], P[1973]):.0f}%', f'{pct(P[1973], P[2025]):.0f}%']
    under = lambda D: sum(D[y] < D[1973] for y in D if y > 1973)
    page = two + [f'In {under(M)} of the 52 years after 1973', f'({under(P)} of 52 with the PCE index)', K(W[1960]), K(W[1973]), K(W[2025]), f'{pct(W[1973], W[2025]):.0f}%'] + [f'{r[4]:+.0f}%'.replace('-', '\u2212') for r in d['school']] + [f'{r[1]:.0f}%' for r in d['share']] + [f'{r[2]:.0f}%' for r in d['share']]
    seventies = [pct(M[y], M[2025]) for y in range(1970, 1980) if y != 1973]; page.append(f'{min(seventies):.0f}% to {max(seventies):.0f}%')
    for f, need in (('ALT.txt', two), ('README.md', page)): bad += [f'{f}: {n}' for n in need if n not in t[f]]
    return bad
if __name__ == '__main__':
    root = os.path.dirname(HERE)
    if sys.argv[1:] == ['--check']:
        t = tempfile.mkdtemp(); d = build(t); bad = [f for f in FILES if not filecmp.cmp(os.path.join(t, f), os.path.join(root, f), False)]
        bad += [] if same_picture(os.path.join(t, 'CARD.png'), os.path.join(root, 'CARD.png')) else ['CARD.png']; w = words(d, root)
        two = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'second_count.py')]).returncode
        print('SAME' if not bad else 'DIFFERENT: ' + ', '.join(bad), len(FILES) + 1, 'files compared |', 'words OK' if not w else 'NOT IN THE WORDS: ' + '; '.join(w), '|', 'second count OK' if not two else 'SECOND COUNT DIFFERS'); sys.exit(bool(bad or w or two))
    elif sys.argv[1:]: sys.exit(__doc__)
    build(root); print('built', len(FILES) + 1, 'files')
