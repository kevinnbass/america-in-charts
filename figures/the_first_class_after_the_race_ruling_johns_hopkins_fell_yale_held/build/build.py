#!/usr/bin/env python3
"""Race in admissions, before and after the ruling of June 2023: tables and the card from the saved files.
  python3 -I build.py           writes ../tables/*.tsv and ../CARD.png
  python3 -I build.py --check   makes tables and card again in memory, compares, and counts the main numbers a second way
Needs Python 3, pdftotext and Pillow (with WOFF2 fonts)."""
import csv, html, io, math, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import *
TAB, CARD = (os.path.join(HERE, '..', d) for d in ('tables', 'CARD.png'))
SIGNERS = [217156, 110404, 211440, 190150, 190415, 182670, 198419, 139658, 162928, 186131, 144050, 215062, 221999, 179867, 130794]
JH, YALE = 162928, 130794

def tsv(rows): return ''.join('\t'.join(str(x) for x in r) + '\n' for r in rows)
def f1(x): return f'{x:.1f}'
def names():
    return {int(r['UNITID']): r['INSTNM'] for r in table('HD2024.zip')}

def pdf(name): return subprocess.run(['pdftotext', '-layout', os.path.join(SRC, name), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
def yale_later():
    """Yale's own counts: fall 2025 as head counts (Common Data Set, table B2), fall 2026 in whole percent (web page)"""
    t = pdf('yale_common_data_set_2025_26.pdf'); t = t[t.index('B2. Enrollment by Racial'):t.index('B3. Persistence')]
    g = lambda w: int(re.search(r'^ *' + w + r'[^\n\d]*?(\d[\d,]*)', t, re.M).group(1).replace(',', ''))
    a = {k: g(w) for k, w in (('total', 'TOTAL'), ('black', 'Black or African'), ('asian', 'Asian'), ('unknown', 'Unknown'))}
    w = open(os.path.join(SRC, 'yale_class_of_2030_ipeds.html'), encoding='utf-8').read(); w = ' '.join(html.unescape(re.sub(r'<[^>]*>', ' ', w)).split())
    w = w[w.index('% of Class of 2030'):]; h = lambda x: re.search(re.escape(x) + r' (\d+)%', w).group(1)
    return a, {2025: {k: f1(share(a, k)) for k in ('black', 'asian', 'unknown')}, 2026: {'black': h('Black or African American'), 'asian': h('Asian'), 'unknown': h('Race/Ethnicity Unknown')}}

def make():
    F = {y: freshmen(y) for y in (2022, 2023, 2024)}; N = names(); T = {}; D = {}
    rows = [['college', 'state', 'admission_rate_fall_2022', 'in_the_comparison', 'freshmen_2023', 'freshmen_2024', 'black_2023', 'black_2024', 'black_pct_2022', 'black_pct_2023',
             'black_pct_2024', 'black_pct_2024_if_all_extra_unknown_were_black', 'result', 'unknown_pct_2023', 'unknown_pct_2024', 'asian_pct_2023', 'asian_pct_2024',
             'hispanic_pct_2023', 'hispanic_pct_2024', 'white_pct_2023', 'white_pct_2024']]
    D['v'] = {'fell': [], 'held': [], 'between': []}
    for c in colleges():
        u = c['id']; a, b, e = F[2022][u], F[2023][u], F[2024][u]; p, q, hi, v = verdict(b, e)
        why = 'yes' if c['free'] else 'no: military academy' if u in ACADEMY else 'no: state had banned it before'
        if c['free']: D['v'][v].append((short(c['name']), p, q, hi))
        rows.append([c['name'], c['state'], f"{100 * c['rate']:.1f}", why, b['total'], e['total'], b['black'], e['black'], f1(share(a, 'black')), f1(p), f1(q), f1(hi), v if c['free'] else '-',
                     *[f1(share(x, k)) for k in ('unknown', 'asian', 'hispanic', 'white') for x in (b, e)]])
    T['1_fifty_colleges_2023_2024.tsv'] = tsv(rows)
    H = {}
    with open(os.path.join(SRC, 'rows_1980_2021.tsv')) as f:
        for r in csv.DictReader(f, delimiter='\t'): H.setdefault(int(r['year']), {})[int(r['unitid'])] = {k: int(r[k]) for k in KEYS}
    H.update(F); D['H'] = H; top = [c for c in colleges() if c['free']]
    rows = [['fall', 'college', 'freshmen', 'black', 'black_pct', 'unknown_pct']]
    for u in (JH, YALE, 166683, 166027):
        for y in sorted(H):
            if u in H[y] and H[y][u]['total']: e = H[y][u]; rows.append([y, short(N[u]), e['total'], e['black'], f1(share(e, 'black')), f1(share(e, 'unknown'))])
    T['2_every_year_1980_2024.tsv'] = tsv(rows)
    rows = [['college', 'black_pct_2023', 'black_pct_2024', 'black_pct_2024_if_all_extra_unknown_were_black', 'black_2023', 'black_2024', 'unknown_pct_2023', 'unknown_pct_2024']]; D['s'] = []
    for u in SIGNERS:
        b, e = F[2023][u], F[2024][u]; p, q, hi, v = verdict(b, e); D['s'].append((short(N[u]), p, q, hi))
        rows.append([N[u], f1(p), f1(q), f1(hi), b['black'], e['black'], f1(share(b, 'unknown')), f1(share(e, 'unknown'))])
    T['3_the_15_that_signed_the_brief.tsv'] = tsv(rows)
    rows = [['fall', 'fell_a_quarter_or_more_even_if_all_extra_unknown_were_black', 'held_within_a_tenth_or_rose', 'between_or_cannot_be_told', 'colleges']]; D['placebo'] = {}
    for y in range(2012, 2025):
        c = {'fell': 0, 'held': 0, 'between': 0}
        for x in top:
            if x['id'] in H[y] and x['id'] in H[y - 1]: c[verdict(H[y - 1][x['id']], H[y][x['id']])[3]] += 1
        D['placebo'][y] = c; rows.append([y, c['fell'], c['held'], c['between'], sum(c.values())])
    T['4_the_same_rule_in_every_year.tsv'] = tsv(rows)
    rows = [['fall', 'freshmen', 'black', 'black_pct', 'asian_pct', 'hispanic_pct', 'white_pct', 'unknown_pct']]
    for y in range(2010, 2025):
        s = {k: sum(H[y][x['id']][k] for x in top if x['id'] in H[y]) for k in KEYS}
        rows.append([y, s['total'], s['black']] + [f1(share(s, k)) for k in ('black', 'asian', 'hispanic', 'white', 'unknown')])
    T['5_the_44_together.tsv'] = tsv(rows)
    # second count: another part of the federal survey, first-year students over twelve months
    rows = [['college', 'fall_survey_2023', 'twelve_months_2023_24', 'fall_survey_2024', 'twelve_months_2024_25']]; D['second'] = {}
    G = {}
    for y, f in ((2023, 'EFFY2024.zip'), (2024, 'EFFY2025.zip')):
        for r in table(f, ('EFFYALEV', ('24', '44'))):
            a = G.setdefault((y, int(r['UNITID'])), [0, 0, 0]); a[0] += n(r['EFYTOTLT']); a[1] += n(r['EFYBKAAT']); a[2] += n(r['EFYUNKNT'])
    for c in top:
        u = c['id']; b, e = G[2023, u], G[2024, u]; D['second'][u] = (b, e)
        rows.append([c['name'], f1(share(F[2023][u], 'black')), f1(100 * b[1] / b[0]), f1(share(F[2024][u], 'black')), f1(100 * e[1] / e[0])])
    T['6_second_count.tsv'] = tsv(rows); D['F'] = F; D['top'] = top
    a, L = yale_later(); D['later'] = L; D['later_counts'] = a
    rows = [['fall', 'black_pct', 'asian_pct', 'unknown_pct', 'black', 'freshmen', 'whose_count']]
    for y in (2022, 2023, 2024): e = F[y][YALE]; rows.append([y, f1(share(e, 'black')), f1(share(e, 'asian')), f1(share(e, 'unknown')), e['black'], e['total'], 'federal'])
    rows.append([2025, L[2025]['black'], L[2025]['asian'], L[2025]['unknown'], a['black'], a['total'], "Yale's own"])
    rows.append([2026, L[2026]['black'], L[2026]['asian'], L[2026]['unknown'], '-', '-', "Yale's own, whole percent"])
    T['7_yale_2022_to_2026.tsv'] = tsv(rows)
    # other ways to count, from other rows of the same files (level 4, all first-time degree-seeking)
    C = dict(total='EFTOTLT', black='EFBKAAT', unknown='EFUNKNT', mixed='EF2MORT', foreign='EFNRALT'); Z = {}
    for y in (2023, 2024): Z[y] = {int(r['UNITID']): {k: n(r[c]) for k, c in C.items()} for r in table(f'EF{y}A.zip', ('EFALEVEL', ('4',)))}
    ways = [('black, as in the finding', lambda e: 100 * e['black'] / e['total']), ('black among U.S. students of known race', lambda e: 100 * e['black'] / (e['total'] - e['unknown'] - e['foreign'])),
            ('black plus all mixed-race', lambda e: 100 * (e['black'] + e['mixed']) / e['total'])]
    rows = [['way_of_counting', 'hopkins_2023', 'hopkins_2024', 'yale_2023', 'yale_2024']] + [[w] + [f1(f(Z[y][u])) for u in (JH, YALE) for y in (2023, 2024)] for w, f in ways]
    T['8_other_ways_to_count.tsv'] = tsv(rows)
    m = lambda u: 1.96 * 100 * math.sqrt(sum((lambda s, t: s * (1 - s) / t)(F[y][u]['black'] / F[y][u]['total'], F[y][u]['total']) for y in (2023, 2024)))
    D['chance'] = {u: (share(F[2024][u], 'black') - share(F[2023][u], 'black'), m(u)) for u in (JH, YALE)}
    D['raw'] = sum(share(F[2024][c['id']], 'black') <= .75 * share(F[2023][c['id']], 'black') for c in top)
    D['hopkins_all_unknown_black'] = verdict(F[2023][JH], F[2024][JH])[2]
    return T, D

def check(T, D):
    bad = 0
    def say(ok, t):
        nonlocal bad; bad += not ok; print('OK  ' if ok else 'BAD ', t)
    for k, t in T.items(): say(open(os.path.join(TAB, k)).read() == t, 'table ' + k)
    F, S = D['F'], D['second']
    # by the second survey, the same verdict rule
    cnt = {'fell': 0, 'held': 0, 'between': 0}; diff = []
    for c in D['top']:
        b, e = S[c['id']]; mk = lambda a: {'total': a[0], 'black': a[1], 'unknown': a[2]}
        v = verdict(mk(b), mk(e))[3]; cnt[v] += 1
        if v != verdict(F[2023][c['id']], F[2024][c['id']])[3]: diff.append(short(c['name']))
    print('second survey, same rule:', cnt, 'against', {k: len(v) for k, v in D['v'].items()}, 'differ:', diff)
    for u in (JH, YALE, 166683):
        for i, y in enumerate((2023, 2024)):
            a = S[u][i]; say(abs(100 * a[1] / a[0] - share(F[y][u], 'black')) < .25, f'{u} {y}: {share(F[y][u], "black"):.2f} and {100 * a[1] / a[0]:.2f} by the other survey')
    say(all(c['fell'] <= 3 for y, c in D['placebo'].items() if y < 2024), 'no ordinary year since 2012 has more than 3 that fell')
    say(D['raw'] == 21, f"{D['raw']} of the 44 down a quarter or more as reported"); say([len(D['v'][k]) for k in ('fell', 'held', 'between')] == [9, 15, 20], '9 fell, 15 held, 20 between')
    for u, w in ((JH, (-6.3, 1.8)), (YALE, (.1, 2.0))): say(tuple(round(x, 1) for x in D['chance'][u]) == w, f'{u}: change {D["chance"][u][0]:+.1f} points, give or take {D["chance"][u][1]:.1f}')
    flat = lambda t: re.sub(r'\s+', ' ', t).replace('\u2019', "'")
    say('no race-neutral alternative presently can fully replace' in flat(pdf('brief_of_15_universities_20220801.pdf')), 'the quotation stands in the brief')
    # the same numbers in the words of the page
    page = {f: open(os.path.join(HERE, '..', f), encoding='utf-8').read() for f in ('README.md', 'ALT.txt')}; L = D['later']; P = lambda y, u: f1(share(F[y][u], 'black')) + '%'
    for f, t in page.items():
        for w in (P(2023, JH), P(2024, JH), P(2023, YALE), P(2024, YALE), f1(D['hopkins_all_unknown_black']) + '%', L[2025]['black'] + '%', L[2026]['black'] + '%', L[2026]['unknown'] + '%'): say(w in t, f'{w} in {f}')
    import draw
    b = io.BytesIO(); draw.lines(D).save(b, 'PNG'); say(open(CARD, 'rb').read() == b.getvalue(), 'CARD.png')
    print('CHECK CLEAN' if not bad else f'{bad} BAD'); return bad

if __name__ == '__main__':
    T, D = make()
    if '--check' in sys.argv: sys.exit(1 if check(T, D) else 0)
    os.makedirs(TAB, exist_ok=True)
    for k, t in T.items(): open(os.path.join(TAB, k), 'w').write(t)
    import draw
    im = draw.lines(D); im.save(CARD); print('CARD.png', im.size)
