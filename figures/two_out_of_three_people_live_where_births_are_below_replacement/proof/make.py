"""python3 make.py           writes tables/*.tsv, ../out/CARD.png, ../out/SPARE_1.png, ../out/SPARE_2.png from source/
python3 make.py --check   counts everything again, compares it with the saved tables, tests each number of text and cards,
                          and does the count a second time from the World Bank's two series
Needs Python 3 and, for the drawing only, matplotlib. One process, under a minute."""
import csv, gzip, io, json, os, sys
sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/source/'; T = H + '/tables/'; OUT = H + '/../out/'
LAST = 2023       # the UN's newest year of estimates; 2024 and later are its projections
LINE = 2.1        # births per woman, the UN's replacement level
CN, IN = 156, 356

def load():
    D = {}
    for r in csv.DictReader(gzip.open(S + 'WPP2024_Demographic_Indicators_Medium.csv.gz', 'rt', encoding='utf-8-sig')):
        if r['LocTypeName'] == 'Country/Area' and int(r['Time']) <= 2026:
            D.setdefault(int(r['Time']), {})[int(r['LocID'])] = (r['Location'], float(r['TFR']), float(r['NRR']), float(r['TPopulation1July']))
    assert sorted(D) == list(range(1950, 2027)) and all(len(v) == 237 for v in D.values())
    return D

def count(rows):
    """rows: name, births per woman, daughters who replace a mother, people (thousands)"""
    rows = list(rows); P = sum(r[3] for r in rows); low = [r for r in rows if r[1] < LINE]; n = [r for r in rows if r[2] < 1]
    return len(low), 100 * sum(r[3] for r in low) / P, len(n), 100 * sum(r[3] for r in n) / P

def tables(D):
    a = [['year', 'countries_and_areas', 'under_2.1', 'share_of_people_pct', 'net_reproduction_under_1', 'share_of_people_pct_net', 'share_pct_without_china_and_india', 'kind']]
    for y in sorted(D):
        c, s, n, q = count(D[y].values()); w = count(v for k, v in D[y].items() if k not in (CN, IN))[1]
        a.append([y, 237, c, f'{s:.1f}', n, f'{q:.1f}', f'{w:.1f}', 'estimate' if y <= LAST else 'projection'])
    b = [['country_or_area', 'births_per_woman_1950', 'births_per_woman_1960', 'births_per_woman_2023', 'people_2023_thousands', 'under_2.1_in_1960', 'under_2.1_in_2023']]
    for k, v in sorted(D[LAST].items(), key=lambda i: i[1][1]):
        b.append([v[0], f'{D[1950][k][1]:.2f}', f'{D[1960][k][1]:.2f}', f'{v[1]:.2f}', f'{v[3]:.1f}', 'yes' if D[1960][k][1] < LINE else 'no', 'yes' if v[1] < LINE else 'no'])
    return {'1_share_by_year_1950_2026': a, '2_every_country_1950_1960_2023': b}

def tsv(rows):
    f = io.StringIO(); csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows); return f.getvalue()

def worldbank():
    J = lambda f: json.load(gzip.open(S + f, 'rt', encoding='utf-8'))[1]
    k = {z['id'] for z in J('wb_countries.json.gz') if z['region']['value'] != 'Aggregates'}
    g = lambda f: {(z['countryiso3code'], int(z['date'])): z['value'] for z in J(f) if z['countryiso3code'] in k and z['value'] is not None}
    t, p = g('wb_SP.DYN.TFRT.IN.json.gz'), g('wb_SP.POP.TOTL.json.gz')
    o = {}
    for y in (1960, 1991, 2020, 2023, 2024):
        c = [i for i in k if (i, y) in t and (i, y) in p]
        o[y] = (len(c), sum(t[i, y] < LINE for i in c), 100 * sum(p[i, y] for i in c if t[i, y] < LINE) / sum(p[i, y] for i in c))
    return o

def check(D):
    bad = 0
    def ok(what, is_, want):
        nonlocal bad; good = is_ == want; bad += not good; print('ok  ' if good else 'BAD ', what, '|', is_)
    for n, rows in tables(D).items(): ok('table ' + n, open(T + n + '.tsv', encoding='utf-8').read() == tsv(rows), True)
    s = {y: count(D[y].values()) for y in D}
    ok('text: two out of three people (2023, at least 66.67)', s[LAST][1] >= 200 / 3, True)
    ok('card: 67% in 2023', round(s[LAST][1]), 67)
    ok('text: one in 25 in 1960', round(100 / s[1960][1]), 25)
    ok('card: 4% in 1960', round(s[1960][1]), 4)
    ok('card: under 1% in 1950', s[1950][1] < 1, True)
    ok('card: under 2.1 in 1960 and 2023', (s[1960][0], s[LAST][0]), (6, 130))
    ok('card: China first under 2.1', min(y for y in D if D[y][CN][1] < LINE), 1991)
    ok('card: India first under 2.1', min(y for y in D if D[y][IN][1] < LINE), 2020)
    ok('card: neither goes back over 2.1', all(D[y][CN][1] < LINE for y in range(1991, 2024)) and all(D[y][IN][1] < LINE for y in range(2020, 2024)), True)
    ok('second way, net reproduction under 1: one in 25 or less then, two in three or more now', s[1960][3] < 5 and s[LAST][3] > 200 / 3, True)
    w = worldbank(); print('     World Bank, year: (economies, under 2.1, share of people)', {y: (a, b, round(c, 1)) for y, (a, b, c) in w.items()})
    ok('second way, World Bank within 0.5 points', all(abs(w[y][2] - s[y][1]) < 0.5 for y in (1960, 1991, 2020, 2023)), True)
    E = {k: (v if k != IN else (v[0], 2.5, 1.1, v[3])) for k, v in D[LAST].items()}
    ok('control: with a planted India of 2.5 the two in three must fail', count(E.values())[1] >= 200 / 3, False)
    print('ALL GOOD' if not bad else f'{bad} BAD'); return bad

PAPER, INK, INK2, MUTED, LN, SOFT, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#9a3e20'
def draw(D):
    os.environ.setdefault('MPLCONFIGDIR', '/tmp/mpl')
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.font_manager import FontProperties as FP
    F = lambda n: FP(fname=H + '/fonts/' + n); SER, REG, SEMI, BOLD = F('Newsreader-650.ttf'), F('Inter-Regular.otf'), F('Inter-SemiBold.otf'), F('Inter-Bold.otf')
    W, HT, DPI = 3000, 3300, 100
    def page(kick, title, sub, foot, src):
        f = plt.figure(figsize=(W / DPI, HT / DPI), dpi=DPI, facecolor=PAPER)
        def t(x, y, s, fp, px, c=INK, **k): return f.text(x / W, 1 - y / HT, s, fontproperties=fp, fontsize=px * .72, color=c, va=k.pop('va', 'baseline'), **k)
        rule = lambda y: f.add_artist(plt.Line2D([135 / W, 1 - 135 / W], [1 - y / HT] * 2, color=LN, lw=3))
        t(135, 165, kick, SEMI, 74, MUTED); rule(218)
        for i, l in enumerate(title): t(130, 405 + 185 * i, l, SER, 178)
        y = 405 + 185 * (len(title) - 1) + 130
        for i, l in enumerate(sub): t(135, y + 96 * i, l, REG, 76, INK2)
        rule(HT - 300); t(135, HT - 195, foot, SEMI, 76, INK2)
        t(135, HT - 95, src, REG, 70, MUTED)
        return f, t, y + 96 * (len(sub) - 1)
    def axes(f, x, y, w, h):
        a = f.add_axes([x / W, 1 - (y + h) / HT, w / W, h / HT], facecolor='none'); [s.set_visible(False) for s in a.spines.values()]; a.tick_params(length=0); return a
    ys = list(range(1950, LAST + 1)); sh = [count(D[y].values())[1] for y in ys]; nn = [count(D[y].values())[0] for y in ys]
    SRC = 'Source: United Nations, World Population Prospects 2024. Estimates end in 2023.'
    def lab(a, x, y, s, fp, px, c, **k): return a.text(x, y, s, fontproperties=fp, fontsize=px * .72, color=c, **k)
    def years(a, lo, extra=()):
        for y in (1950, 1970, 1990, 2010, 2023): lab(a, y, lo, str(y), REG, 76, MUTED, ha='center', va='top')

    # CARD: share of the world's people
    f, t, y0 = page('THE WHOLE WORLD, 1950 TO 2023', ['Two of three people live where', 'too few babies are born'],
        ['Share of people living in a country with fewer than', '2.1 births per woman, the level that replaces the parents'],
        f'Under that level: {nn[ys.index(1960)]} countries and territories in 1960, {nn[-1]} in 2023.', SRC)
    a = axes(f, 330, y0 + 130, 2030, HT - 300 - 170 - (y0 + 130)); a.set_xlim(1950, LAST); a.set_ylim(0, 80); a.set_xticks([]); a.set_yticks([])
    for v in (0, 20, 40, 60, 80):
        a.plot([1950, LAST], [v, v], color=INK if v == 0 else LN, lw=3, zorder=1, clip_on=False); lab(a, 1948.8, v, f'{v}%', REG, 76, MUTED, ha='right', va='center')
    a.fill_between(ys, sh, color=ACC, alpha=1, lw=0, zorder=2); a.plot(ys, sh, color=ACCT, lw=9, zorder=3, clip_on=False, solid_joinstyle='round')
    years(a, -2)
    a.plot([1960], [sh[10]], 'o', ms=26, color=INK, clip_on=False, zorder=4)
    lab(a, 1960, 8.2, '1960', SEMI, 76, INK2, ha='center', va='bottom'); lab(a, 1960, 11.6, '4%', SER, 170, INK, ha='center', va='bottom')
    lab(a, 1989.6, 45.5, '1991: China\nfalls under 2.1', SEMI, 80, INK2, ha='right', va='top', linespacing=1.15, bbox=dict(fc=PAPER, ec='none', pad=3), zorder=1.5)
    lab(a, 2018.6, 68.5, '2020: India\nfalls under 2.1', SEMI, 80, INK2, ha='right', va='top', linespacing=1.15, bbox=dict(fc=PAPER, ec='none', pad=3), zorder=1.5)
    a.plot([LAST], [sh[-1]], 'o', ms=26, color=ACCT, clip_on=False, zorder=4)
    lab(a, LAST + 1.3, sh[-1], '67%', SER, 225, ACCT, ha='left', va='center'); lab(a, LAST + 1.6, sh[-1] - 8, 'in 2023', SEMI, 80, ACCT, ha='left', va='center')
    f.savefig(OUT + 'CARD.png', facecolor=PAPER); plt.close(f)

    # SPARE 1: every country a line
    f, t, y0 = page('EVERY COUNTRY AND TERRITORY, 1950 TO 2023', ['In 1960 almost no country had', 'too few babies. Now most do.'],
        ['Births per woman, one line for each of 237 places. Red: under 2.1,', 'the level that replaces the parents'], 'Two of three people live under the line. In 1960 it was one in 25.', SRC)
    a = axes(f, 230, y0 + 130, 2230, HT - 300 - 170 - (y0 + 130)); a.set_xlim(1950, LAST); a.set_ylim(0, 9.2); a.set_xticks([]); a.set_yticks([])
    for k in D[LAST]:
        v = [D[y][k][1] for y in ys]; a.plot(ys, v, color=INK2, lw=2.2, alpha=.28, zorder=2)
        low = [q if q < LINE else float('nan') for q in v]; a.plot(ys, low, color=ACC, lw=3, alpha=.75, zorder=3)
    for v in range(0, 9, 2): lab(a, 1948.8, v, str(v), REG, 76, MUTED, ha='right', va='center')
    a.plot([1950, LAST], [0, 0], color=INK, lw=3); a.plot([1950, LAST], [LINE, LINE], color=INK, lw=7, zorder=5); years(a, -.2)
    lab(a, LAST + 1, LINE, '2.1', SER, 170, INK, ha='left', va='center')
    lab(a, LAST + 1, 4.6, '107\nabove', BOLD, 92, INK2, ha='left', va='center'); lab(a, LAST + 1, 1.0, '130\nunder', BOLD, 92, ACCT, ha='left', va='center')
    f.savefig(OUT + 'SPARE_1.png', facecolor=PAPER); plt.close(f)

    # SPARE 2: every country a dot, 1960 above 2023
    f, t, y0 = page('EVERY COUNTRY AND TERRITORY, 1960 AND 2023', ['Most countries now have', 'too few babies. In 1960: six.'],
        ['One dot for each of 237 places, by births per woman. Red: under 2.1,', 'the level that replaces the parents'], 'Two of three people live in a red one. In 1960 it was one in 25.', SRC)
    YM = 28; top = y0 + 110; h = (HT - 300 - 150 - top) / 2
    for j, y in enumerate((1960, LAST)):
        a = axes(f, 480, top + j * h, 2385, h - 50); a.set_xlim(.4, 8.4); a.set_ylim(0, YM); a.set_xticks([]); a.set_yticks([]); st = {}
        for v in sorted(q[1] for q in D[y].values()):
            b = int((v + 1e-9) / .1); lowv = v < LINE   # bins of 0.1, so that no pile straddles 2.1
            key = b; st[key] = st.get(key, 0) + 1; a.plot([b * .1 + .05], [st[key] - .5], 'o', ms=20, color=ACC if lowv else MUTED, mec=PAPER, mew=1, clip_on=False)
        a.plot([.4, 8.4], [0, 0], color=INK, lw=3)
        t(135, top + j * h + 230, str(y), SER, 170, INK)
        c = count(D[y].values())[0]; t(135, top + j * h + 350, f'{c} under', SEMI, 80, ACCT); t(135, top + j * h + 445, 'the line', SEMI, 80, ACCT)
        print('tallest pile', y, max(st.values()))
        for v in range(1, 9): lab(a, v, -1.1, str(v), REG, 72, MUTED, ha='center', va='top')
    f.savefig(OUT + 'SPARE_2.png', facecolor=PAPER); plt.close(f)

if __name__ == '__main__':
    D = load()
    if '--check' in sys.argv: sys.exit(1 if check(D) else 0)
    os.makedirs(T, exist_ok=True)
    for n, rows in tables(D).items(): open(T + n + '.tsv', 'w', encoding='utf-8').write(tsv(rows))
    draw(D)
