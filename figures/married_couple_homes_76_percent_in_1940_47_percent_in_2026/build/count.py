#!/usr/bin/env python3
"""Homes headed by a married couple: makes the tables from the official workbooks in sources/ (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and the words of the page; exit 1 on any difference"""
import csv, hashlib, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sheet(n):
    """{year: [rows of the year, the first printed one first]}; a row is {column: value}"""
    (c,), rows = book.read(f'{ROOT}/sources/hh{n}.xls').values(), {}
    for k, v in c.items(): m = re.fullmatch(r'([A-Z]+)(\d+)', k); rows.setdefault(int(m[2]), {})[m[1]] = v
    out, stop = {}, False
    for r in sorted(rows):
        m = re.match(r'(\d{4})(\.0|[a-z]| Census)?$', str(rows[r].get('A', '')))
        if n == 7 and m and int(m[1]) in out and int(m[1]) == 2023: break      # the next group of households begins
        if m and isinstance(rows[r].get('B'), float): out.setdefault(int(m[1]), []).append(rows[r])
    return out
H1, H3, H4, H7 = (sheet(n) for n in (1, 3, 4, 7)); YEARS = sorted(H1); first = lambda H, y: H[y][0]
def share(y, i=0): r = H1[y][i]; return 100 * r['D'] / r['B']
def other(y): r = first(H1, y); return r['B'] - r['D']
def alone(y): r = first(H4, y); return 100 * r['C'] / r['B']
def rest(y): return 100 - share(y) - alone(y)
def old(y): r = first(H3, y); return 100 * (r['I'] + r['J']) / r['B']
AGES = dict(zip('CDEFGHIJ', ('under 25', '25 to 29', '30 to 34', '35 to 44', '45 to 54', '55 to 64', '65 to 74', '75 and older')))
def ages(y): r = first(H3, y); s = sum(r[c] for c in AGES); return [100 * r[c] / s for c in AGES]
def age_limit():
    """most points that a new mix of the eight age groups can move any share, if the share inside each group stays as it was"""
    return sum(max(0, b - a) for a, b in zip(ages(1960), ages(2026)))
def kind(y, cols): r = first(H7, y); return 100 * sum(r[c] for c in cols) / r['B']
UP = [b for a, b in zip(YEARS, YEARS[1:]) if b - a == 1 and share(b) > share(a)]; BELOW = [y for y in YEARS if share(y) < 50]
n = lambda v: str(int(v)); p = lambda v: f'{v:.2f}'; mil = lambda v: f'{v / 1000:.1f}'
def tables():
    T = {'1_married_couple_homes_every_year_1940_2026.tsv': [['year', 'all_homes_thousands', 'married_couple_thousands', 'other_relatives_no_spouse_thousands', 'no_relatives_or_alone_thousands', 'married_couple_percent', 'percent_by_the_second_estimate_of_the_year']] + [[y, n(r['B']), n(r['D']), n(r['F'] + r['G']), n(r['I']), p(share(y)), p(share(y, 1)) if len(H1[y]) > 1 else ''] for y in YEARS for r in [first(H1, y)]],
         '2_one_person_homes_1960_2026.tsv': [['year', 'all_homes_thousands', 'one_person_thousands', 'one_person_percent']] + [[y, n(first(H4, y)['B']), n(first(H4, y)['C']), p(alone(y))] for y in sorted(H4)],
         '3_age_of_the_householder_1960_2026.tsv': [['age', 'homes_1960_thousands', 'homes_2026_thousands', 'percent_1960', 'percent_2026', 'change_points']] + [[AGES[c], n(first(H3, 1960)[c]), n(first(H3, 2026)[c]), p(a), p(b), f'{b - a:+.2f}'] for c, a, b in zip(AGES, ages(1960), ages(2026))],
         '4_kinds_of_homes_2007_2023.tsv': [['year', 'all_homes_thousands', 'married_couple_percent', 'unmarried_couple_percent', 'mother_or_father_no_partner_percent', 'living_alone_percent', 'other_percent']] + [[y, n(first(H7, y)['B'])] + [p(kind(y, c)) for c in ('C', 'D', 'EF', 'GH', 'I')] for y in sorted(H7)]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows(): return [f'| {y} | {share(y):.1f}% | {mil(first(H1, y)["D"])} | {mil(other(y))} | {mil(first(H1, y)["B"])} |' for y in YEARS]
def said():
    """numbers in words as they stand in README.md, LIMITS.md, ALT.txt, each made here from the workbooks"""
    s, f = share, first
    return {'README.md': [f'In 1940, {s(1940):.0f}% of American homes were headed by a married couple. In 2026 it was {s(2026):.0f}%.', f'{s(1940):.2f}% in 1940 and {s(2026):.2f}% in 2026, a fall of {s(1940) - s(2026):.1f} points',
        f'highest in {max(YEARS, key=s)}, {max(map(s, YEARS)):.1f}%, and lowest in {min(YEARS, key=s)}, {min(map(s, YEARS)):.1f}%', f'{s(2008):.2f}% in 2008', f'{s(2009):.2f}% in 2009', f'since {BELOW[1]}', f'between 1970 and 1980, from {s(1970):.1f}% to {s(1980):.1f}%',
        f'from {mil(f(H1, 1940)["D"])} million to {mil(f(H1, 2026)["D"])} million', f'from {mil(other(1940))} million to {mil(other(2026))} million',
        f'| Headed by a married couple | {s(1960):.1f}% | {s(2026):.1f}% | {s(2026) - s(1960):+.1f} points |', f'| One person living alone | {alone(1960):.1f}% | {alone(2026):.1f}% | {alone(2026) - alone(1960):+.1f} points |', f'| Every other home | {rest(1960):.1f}% | {rest(2026):.1f}% | {rest(2026) - rest(1960):+.1f} points |',
        f'{mil(f(H4, 2026)["C"])} million homes', f'from {old(1960):.1f}% in 1960 to {old(2026):.1f}% in 2026', f'at most {age_limit():.1f} of the {s(1960) - s(2026):.1f} points', f'from {kind(2007, "D"):.1f}% of homes in 2007 to {kind(2023, "D"):.1f}% in 2023', f'from {kind(2007, "EF"):.1f}% to {kind(2023, "EF"):.1f}%',
        f'rose in {len(UP)} of the {len(YEARS) - 2} yearly steps', f'{100 * f(H1, 2026)["D"] / f(H1, 2026)["C"]:.1f}% of them in 2026', f'from {s(2025):.1f}% in 2025 to {s(2026):.1f}%'],
      'LIMITS.md': [f'{len(YEARS)} years', f'{s(2008):.2f}%', 'The years are ' + ', '.join(str(y) for y in YEARS if len(H1[y]) > 1) + '.', f'{max(abs(share(y) - share(y, 1)) for y in YEARS if len(H1[y]) > 1):.2f} points', f'{age_limit():.1f} points'],
      'ALT.txt': [f'{s(1940):.0f} percent in 1940', f'{max(map(s, YEARS)):.0f} percent in 1949', f'{s(1970):.0f} percent in 1970', f'{s(2026):.0f} percent in 2026', f'{mil(f(H1, 1940)["D"])} and {mil(f(H1, 2026)["D"])} million', f'{mil(other(1940))} and {mil(other(2026))} million', f'{mil(f(H4, 2026)["C"])} million']}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    with open(f'{ROOT}/sources.tsv', encoding='utf-8') as f: pins = {r['file_here']: r['sha256_of_the_official_file'] for r in csv.DictReader(f, delimiter='\t')}
    for k in (1, 3, 4, 7):
        with open(f'{ROOT}/sources/hh{k}.xls', 'rb') as f: ok(f'hh{k}.xls is the official file', hashlib.sha256(f.read()).hexdigest() == pins[f'hh{k}.xls'])
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', encoding='utf-8') as f: ok('table ' + k, f.read() == x)
    for k, v in said().items():
        with open(f'{ROOT}/{k}', encoding='utf-8') as f: t = f.read()
        for x in v: ok(f'{k} says: {x}', x in t)
        if k == 'README.md': ok('rows of every year on the page', [l for l in t.splitlines() if re.match(r'\| \d{4} \|', l)] == page_rows())
    ok('years printed', YEARS == [1940] + list(range(1947, 2027)))
    ok('years below half', BELOW == [2008] + list(range(2010, 2027)))
    ok('1940 and 2026, thousands', [[first(H1, y)[c] for c in 'DB'] for y in (1940, 2026)], [[26571, 34949], [64720, 137100]])
    ok('all homes are the same in the tables of kind, size and age, 1960 and 2026', all(first(H, y)['B'] == first(H1, y)['B'] for H in (H3, H4) for y in (1960, 2026)))
    ok('the kinds of homes add up to all homes, within 50 thousand (2026 is rounded to four digits)', all(abs(r['D'] + r['F'] + r['G'] + r['I'] - r['B']) <= 50 for y in YEARS for r in H1[y]))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for k, x in tables().items():
        with open(f'{ROOT}/tables/{k}', 'w', encoding='utf-8') as f: f.write(x)
