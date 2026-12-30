#!/usr/bin/env python3
"""China's electricity against America, the EU and India: the tables and the card from the saved sources.

  python3 build.py            writes ../tables/*.tsv and ../CARD.png
  python3 build.py --check    makes the tables again in memory, compares them, runs the second counts,
                              looks for the numbers in README.md and ALT.txt

Needs Python 3, Pillow, pdftotext (poppler). Reads only ../sources. Unit: billion kilowatt-hours (= TWh)."""
import csv, html, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC, TAB = (os.path.join(ROOT, d) for d in ('sources', 'tables'))
CN, US, EU, IN, WO = 'China', 'United States', 'European Union (27)', 'India', 'World'
CODE = {CN: 'CHN', US: 'USA', EU: 'EU27', IN: 'IND', WO: 'WORL'}       # EIA's own codes
WB = {CN: 'CHN', US: 'USA', EU: 'EUU', IN: 'IND', WO: 'WLD'}           # World Bank's
YEARS = range(1980, 2026); LAST = 2025

def load():
    """EIA, International Energy Statistics, net generation; people from the World Bank"""
    raw = {}
    with open(os.path.join(SRC, 'eia_international_electricity.ndjson'), encoding='utf-8') as f:
        for l in f:
            r = json.loads(l); assert r['units'] == 'billion kilowatthours'
            raw[r['series_id']] = {int(y): float(v) for y, v in r['data'] if isinstance(v, (int, float))}
    get = lambda fuel, c: raw['INTL.%s-12-%s-BKWH.A' % (fuel, CODE[c])]
    d = {'raw': raw, 'gen': {c: get(2, c) for c in CODE}, 'coal': {c: get(30, c) for c in (CN, US)}, 'nuc': {c: get(27, c) for c in (CN, US)}, 'pop': {c: {} for c in CODE}}
    for x in json.load(open(os.path.join(SRC, 'worldbank_population.json')))[1]:
        for c, k in WB.items():
            if x['countryiso3code'] == k and x['value']: d['pop'][c][int(x['date'])] = float(x['value'])
    for c in CODE: assert sorted(d['gen'][c]) == list(YEARS), c
    return d

def ember(col='electricity_generation'):
    g = {c: {} for c in CODE}
    with open(os.path.join(SRC, 'owid_energy_data.csv'), encoding='utf-8') as f:
        for x in csv.DictReader(f):
            if x['country'] in g and x[col]: g[x['country']][int(x['year'])] = float(x[col])
    return g

def text(name):
    t = open(os.path.join(SRC, name), encoding='utf-8', errors='replace').read()
    t = re.sub(r'<(script|style)[\s\S]*?</\1>', '', t)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t)))

def tables(d):
    g = d['gen']; T = {}
    rows = [['year', 'china', 'united_states', 'european_union_27', 'india', 'us_eu_india_together', 'china_minus_the_three', 'world']]
    for y in YEARS:
        s = g[US][y] + g[EU][y] + g[IN][y]
        rows.append([y] + ['%.1f' % v for v in (g[CN][y], g[US][y], g[EU][y], g[IN][y], s, g[CN][y] - s, g[WO][y])])
    T['generation_1980_2025.tsv'] = rows
    w = g[WO][2025]; rows = [['who', 'billion_kwh_2025', 'percent_of_world']]
    n = (CN, US, EU, IN); rest = w - sum(g[c][2025] for c in n)
    for c in n: rows.append([c, '%.1f' % g[c][2025], '%.2f' % (100 * g[c][2025] / w)])
    rows.append(['Everybody else', '%.1f' % rest, '%.2f' % (100 * rest / w)])
    T['share_of_world_2025.tsv'] = rows
    rows = [['year', 'china_kwh_per_person', 'united_states', 'european_union_27']]
    for y in YEARS: rows.append([y] + ['%.0f' % (g[c][y] * 1e9 / d['pop'][c][y]) for c in (CN, US, EU)])
    T['per_person_1980_2025.tsv'] = rows
    rows = [['fuel', 'year', 'china', 'united_states']]
    for k in ('coal', 'nuc'):
        for y in (2000, 2005, 2010, 2015, 2020, 2025): rows.append([{'nuc': 'nuclear'}.get(k, k), y, '%.1f' % d[k][CN][y], '%.1f' % d[k][US][y]])
    T['coal_and_nuclear.tsv'] = rows
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}

def eurostat(name, pick):
    d = json.load(open(os.path.join(SRC, name))); size, ids = d['size'], d['id']; out = {}
    t = d['dimension']['time']['category']['index']
    base = 0
    for i, s in zip(ids, size):
        j = pick.get(i, 0) if i != 'time' else 0
        base = base * s + (d['dimension'][i]['category']['index'][j] if isinstance(j, str) else j)
    for y, j in t.items():
        v = d['value'].get(str(base + j))
        if v is not None: out[y] = v / 1000
    return out

def second(d):
    """every main number again from another office's file; stops at the first that does not agree"""
    g, o = d['gen'], ember(); out = [['what', 'main_count_eia', 'second_count', 'second_source', 'verdict']]
    def row(what, a, b, src, ok): out.append([what, a, b, src, 'OK' if ok else 'DIFFERS'])
    near = lambda a, b, p: abs(a - b) <= p / 100 * b
    three = lambda q, y: q[US][y] + q[EU][y] + q[IN][y]
    n0 = lambda v: '%.0f' % v
    f = lambda s: int(s.replace(',', '')) / 1000
    # EIA's words of Nov. 27, 2026
    w = text('eia_world_generation_20261127.html')
    for s in ('to 10.7 trillion kWh in 2025', 'more than one-third of the world', 'producing 4.5 trillion kWh', 'India generated 2.1 trillion kWh', 'generated 31.8 trillion kilowatthours'): assert s in w, s
    row('2025: China, America, India, world', ', '.join(n0(g[c][2025]) for c in (CN, US, IN, WO)), '10.7, 4.5, 2.1, 31.8 trillion', 'EIA article, Nov. 27, 2026', [round(g[c][2025] / 1000, 1) for c in (CN, US, IN, WO)] == [10.7, 4.5, 2.1, 31.8])
    fl = text('eia_flat_demand_20250513.html')
    for s in ('U.S. electricity consumption was essentially flat for nearly two decades', 'offset by efficiency improvements and other structural changes in the economy, such as the transition from manufacturing to service sectors'): assert s in fl, s
    # China
    n = text('china_nbs_communique_2025.html'); c25 = float(re.search(r'Electricity 100 million kilowatt-hours ([\d.]+)', n)[1]) / 10
    row('China 2025', n0(g[CN][2025]), n0(c25) + ' gross', 'China National Bureau of Statistics, communique for 2025, table 4', near(g[CN][2025], c25, 1.5))
    yb = {1990: 6212, 1995: 10077, 2000: 13556, 2005: 25003, 2010: 42072, 2015: 58146, 2020: 77791, 2023: 94564, 2024: 100869}  # read off the picture of table 9-6
    row('China 1990 and 2024 (nine years compared)', '%.0f, %.0f' % (g[CN][1990], g[CN][2024]), '621, 10087 gross', 'China Statistical Yearbook 2026, table 9-6, read off the picture', all(near(g[CN][y], v / 10, 6) for y, v in yb.items()))
    # America
    e = text('eia_annual_table_1-1.html')
    a = re.search(r'All Energy Sources Utility Scale Facilities ([\d,]+)', e); b = re.search(r'Estimated Small Scale Solar Photovoltaic Small Scale Facilities ([\d,]+)', e)
    small = f(b[1]); u25 = f(a[1]) + small
    row('America 2025', n0(g[US][2025]), n0(u25), 'EIA, Electric Power Annual, table 1.1, with small solar', near(g[US][2025], u25, .5))
    mer = {}
    for x in csv.DictReader(open(os.path.join(SRC, 'eia_monthly_energy_review_table_7-2a.csv'), encoding='utf-8')):
        if x['MSN'] == 'ELETPUS' and x['YYYYMM'].endswith('13'): mer[int(x['YYYYMM'][:4])] = float(x['Value']) / 1000
    gu, gm = 100 * (g[US][2025] / g[US][2005] - 1), 100 * ((mer[2025] + small) / mer[2005] - 1)
    row('America, growth 2005 to 2025 in percent', '%.1f' % gu, '%.1f' % gm, 'EIA, Monthly Energy Review, table 7.2a, with small solar', abs(gu - gm) < .5 and round(gu) == 12)
    row('China, times as much in 2025 as in 2005', '%.2f' % (g[CN][2025] / g[CN][2005]), '%.2f' % (c25 / (yb[2005] / 10)), 'China NBS, communique for 2025 and yearbook table 9-6', min(g[CN][2025] / g[CN][2005], c25 * 10 / yb[2005]) > 4)
    row('America 1980', n0(g[US][1980]), n0(mer[1980]), 'the same', near(g[US][1980], mer[1980], .5))
    # European Union
    members = 'AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE'.split(); assert len(members) == 27
    row('European Union 2025, its 27 members added', '%.1f' % g[EU][2025], '%.1f' % sum(d['raw']['INTL.2-12-%s-BKWH.A' % m][2025] for m in members), 'EIA, country by country', near(g[EU][2025], sum(d['raw']['INTL.2-12-%s-BKWH.A' % m][2025] for m in members), .1))
    eg = eurostat('eurostat_gross_net_annual.json', {'nrg_bal': 'GEP'}); em = eurostat('eurostat_net_monthly.json', {})
    n25 = sum(v for k, v in em.items() if k.startswith('2025')); assert sum(k.startswith('2025') for k in em) == 12
    row('European Union 2025', n0(g[EU][2025]), n0(n25) + ' net; gross in 2024: ' + n0(eg['2024']), 'Eurostat', near(g[EU][2025], n25, 4))
    # the finding
    lead = lambda q, y: q[CN][y] - three(q, y)
    row('China over the three together, 2025', '+' + n0(lead(g, 2025)), '+' + n0(lead(o, 2025)), 'Ember, through Our World in Data', lead(o, 2025) > 0)
    worst = c25 * .94 - u25 - eg['2024'] - 2100
    row('the same, every number turned against the claim', '', '+' + n0(worst), 'China NBS less 6% own use, EIA, Eurostat gross, India 2,100', worst > 0)
    t = subprocess.run(['pdftotext', '-layout', os.path.join(SRC, 'un_energy_yearbook_2023_table33.pdf'), '-'], capture_output=True, text=True, check=True).stdout
    un = {}
    for c in (CN, US, IN):
        i = re.search(r'^ *' + c + r' +2020 ', t, re.M).start()
        un[c] = {int(x[1]): f(x[2]) for x in (re.search(r'(20\d\d) +\*?([\d,]+)', l) for l in t[i:].split('\n')[:4])}
    d22, d23 = (un[CN][y] - un[US][y] - un[IN][y] - eg[str(y)] for y in (2022, 2023))
    first = [next(y for y in YEARS if y in q[CN] and lead(q, y) > 0) for q in (g, o)]
    row('first year China is over the three', str(first[0]), '%d; and 2022: %.0f, 2023: +%.0f' % (first[1], d22, d23), 'Ember; UN Energy Statistics Yearbook 2023, table 33, with Eurostat, all gross', first == [2023, 2023] and d22 < 0 < d23)
    row('China ahead of America from', str(next(y for y in YEARS if g[CN][y] > g[US][y])), str(next(y for y in range(1985, 2026) if o[CN][y] > o[US][y])), 'Ember', all(q[CN][y] > q[US][y] for q in (g, o) for y in range(2010, 2026)))
    row('times America over China, 1980 and 1985', '%.1f, %.1f' % (g[US][1980] / g[CN][1980], g[US][1985] / g[CN][1985]), '1985: %.1f' % (o[US][1985] / o[CN][1985]), 'Energy Institute, through Our World in Data', g[US][1980] / g[CN][1980] > 8)
    row('times China over America, 2025', '%.2f' % (g[CN][2025] / g[US][2025]), '%.2f' % (o[CN][2025] / o[US][2025]), 'Ember', min(q[CN][2025] / q[US][2025] for q in (g, o)) > 2)
    row('percent of the world 2025: China, America', '%.1f, %.1f' % (100 * g[CN][2025] / g[WO][2025], 100 * g[US][2025] / g[WO][2025]), '%.1f, %.1f' % (100 * o[CN][2025] / o[WO][2025], 100 * o[US][2025] / o[WO][2025]), 'Ember', abs(100 * g[CN][2025] / g[WO][2025] - 100 * o[CN][2025] / o[WO][2025]) < 1)
    op, oc, ok_ = ember('population'), ember('coal_electricity'), ember('per_capita_electricity')
    a, b = (q[CN][2025] / q[US][2025] for q in (d['pop'], op))
    row('people 2025, China over America', '%.1f' % a, '%.1f' % b, 'population in the file of Our World in Data', near(a, b, 3))
    pp = lambda c, y: g[c][y] * 1e9 / d['pop'][c][y]
    row('per person, America over China: 1980, 1985, 2025', '%.1f, %.1f, %.2f' % tuple(pp(US, y) / pp(CN, y) for y in (1980, 1985, 2025)), '1985: %.1f, 2025: %.2f' % tuple(ok_[US][y] / ok_[CN][y] for y in (1985, 2025)), 'per_capita_electricity in the file of Our World in Data', near(pp(US, 2025) / pp(CN, 2025), ok_[US][2025] / ok_[CN][2025], 3))
    row('per person 2025, China against the EU', '%.0f against %.0f' % (pp(CN, 2025), pp(EU, 2025)), '%.0f against %.0f' % (ok_[CN][2025], ok_[EU][2025]), 'the same', pp(CN, 2025) > pp(EU, 2025) and ok_[CN][2025] > ok_[EU][2025])
    for c, k, y, pat, src in ((US, 'coal', 2025, r'Coal Utility Scale Facilities ([\d,]+)', e), (US, 'nuc', 2025, r'Nuclear Utility Scale Facilities ([\d,]+)', e)):
        v = f(re.search(pat, src)[1]); row('American %s 2025' % {'nuc': 'nuclear'}.get(k, k), n0(d[k][c][y]), n0(v), 'EIA table 1.1', near(d[k][c][y], v, 1))
    v = float(re.search(r'Nuclear-power 100 million kilowatt-hours ([\d.]+)', n)[1]) / 10
    row('Chinese nuclear 2025', n0(d['nuc'][CN][2025]), n0(v) + ' gross', 'China NBS', near(d['nuc'][CN][2025], v, 12))
    row('Chinese coal against all of America, 2025', '%.0f against %.0f' % (d['coal'][CN][2025], g[US][2025]), '%.0f against %.0f' % (oc[CN][2025], o[US][2025]), 'Ember', d['coal'][CN][2025] > g[US][2025] and oc[CN][2025] > o[US][2025])
    nc, no = g[CN][2025] - d['coal'][CN][2025], o[CN][2025] - oc[CN][2025]
    row('China without its coal plants against all of America, 2025', '%.0f against %.0f' % (nc, g[US][2025]), '%.0f against %.0f' % (no, o[US][2025]), 'Ember', nc > g[US][2025] and no > o[US][2025])
    row('percent of China\'s electricity from coal, 2025', '%.1f' % (100 * d['coal'][CN][2025] / g[CN][2025]), '%.1f' % (100 * oc[CN][2025] / o[CN][2025]), 'Ember', min(d['coal'][CN][2025] / g[CN][2025], oc[CN][2025] / o[CN][2025]) > .5)
    bad = [r for r in out if r[-1] == 'DIFFERS']
    if bad: sys.exit('SECOND COUNT DIFFERS: %s' % bad)
    return '\n'.join('\t'.join(r) for r in out) + '\n'

# ---------- the look: one table of colours and type ----------
PAPER, INK, INK2, MUTED, LINE, ACC, ACCD = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
G1, G2, G3 = '#3b3a36', '#8d897e', '#bdb8ab'
S, W, M = 2, 3000, 135                                        # drawn at twice the size, then made smaller: smooth edges

class Card:
    def __init__(self, h, kicker, title, sub, foot):
        from PIL import Image, ImageDraw
        self.h = h; self.im = Image.new('RGB', (W * S, h * S), PAPER); self.d = ImageDraw.Draw(self.im)
        self.t(M, 175, kicker.upper(), 72, 600, MUTED, sp=7); self.rule(212)
        z = 184
        while max(self.width(l, z, 660, True) for l in title) > W - 2 * M: z -= 2
        y = 390
        for l in title: self.t(M, y, l, z, 660, INK, serif=True); y += 208
        self.t(M, y - 68, sub, 84, 400, INK2); self.top = y - 20
        fy = h - 78 - 92 * (len(foot) - 1); self.rule(fy - 118); self.bottom = fy - 118
        for i, l in enumerate(foot): self.t(M, fy + 92 * i, l, 74, 600 if i == 0 else 400, INK2 if i == 0 else MUTED)
    def font(self, size, w, serif=False):
        from PIL import ImageFont
        f = ImageFont.truetype(os.path.join(HERE, 'fonts', 'newsreader.woff2' if serif else 'inter.woff2'), size * S)
        v = []
        for a in f.get_variation_axes():
            nm = a['name'].decode() if isinstance(a['name'], bytes) else a['name']
            v.append(w if 'eight' in nm else min(a['maximum'], max(a['minimum'], 72 if serif else 28)))
        f.set_variation_by_axes(v); return f
    def width(self, s, size, w, serif=False): return self.d.textlength(s, font=self.font(size, w, serif)) / S
    def t(self, x, y, s, size, w=400, fill=INK, a='l', serif=False, sp=0):
        f = self.font(size, w, serif)
        if sp:
            for ch in s: self.d.text((x * S, y * S), ch, font=f, fill=fill, anchor='ls'); x += self.d.textlength(ch, font=f) / S + sp
            return
        wd = self.d.textlength(s, font=f) / S
        right = x + (wd if a == 'l' else wd / 2 if a == 'm' else 0)
        if right > W - 60: sys.exit('text runs off the card: ' + s)
        self.d.text((x * S, y * S), s, font=f, fill=fill, anchor=a + 's')
    def rect(self, x0, y0, x1, y1, fill, r=0): self.d.rounded_rectangle([x0 * S, y0 * S, x1 * S - 1, y1 * S - 1], r * S, fill=fill)
    def rule(self, y, x0=M, x1=W - M, w=4, fill=LINE): self.rect(x0, y - w / 2, x1, y + w / 2, fill)
    def poly(self, pts, fill): self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
    def line(self, pts, fill, w): 
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=w * S, joint='curve')
        for x, y in pts: self.dot(x, y, w / 2, fill)
    def dot(self, x, y, r, fill): self.d.ellipse([(x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S], fill=fill)
    def save(self, name):
        from PIL import Image
        assert self.h <= 1.25 * W
        self.im.resize((W, self.h), Image.LANCZOS).save(os.path.join(ROOT, name), optimize=True)

def c0(v): return format(round(v), ',')

def card(d):
    g = d['gen']; k = Card(3600, 'Electricity made in a year, 1980 to 2025', ['China makes more electricity than', 'America, the EU and India combined.'],
        'Billion kilowatt-hours a year', ['In 1980 America alone made eight times as much as China.', 'Source: U.S. Energy Information Administration (EIA),', 'International Energy Statistics, net generation. 2025 is preliminary.'])
    x0, x1, yb, yt, top = 400, 2210, k.bottom - 150, k.top + 110, 11100
    X = lambda y: x0 + (x1 - x0) * (y - 1980) / 45; Y = lambda v: yb - (yb - yt) * v / top
    for v in (2000, 4000, 6000, 8000, 10000): k.rule(Y(v), M, x1, 4); k.t(M, Y(v) - 16, c0(v), 72, 400, MUTED)
    low = [0.0] * 46; assert 7.5 < g[US][1980] / g[CN][1980] < 8.5
    for c, col in ((US, G1), (EU, G2), (IN, G3)):
        up = [a + g[c][y] for a, y in zip(low, YEARS)]
        k.poly([(X(y), Y(v)) for y, v in zip(YEARS, up)] + [(X(y), Y(v)) for y, v in reversed(list(zip(YEARS, low)))], col)
        mid = Y((up[-1] + low[-1]) / 2)
        k.t(x1 + 45, mid - 14, {US: 'America', EU: 'The EU', IN: 'India'}[c], 90, 700, INK if c == US else INK2); k.t(x1 + 45, mid + 82, c0(g[c][2025]), 90, 400, INK if c == US else INK2)
        low = up
    k.dot(x0, Y(g[CN][1980]), 33, PAPER)
    k.line([(X(y), Y(g[CN][y])) for y in YEARS], PAPER, 46); k.line([(X(y), Y(g[CN][y])) for y in YEARS], ACC, 28); k.dot(X(2025), Y(g[CN][2025]), 34, ACC)
    k.t(x1 + 60, Y(g[CN][2025]) - 26, 'China', 124, 700, ACCD); k.t(x1 + 60, Y(g[CN][2025]) + 102, c0(g[CN][2025]), 124, 700, ACCD)
    yl = Y(g[CN][1980]) - 90                                    # the label sits right on the start of the line
    k.dot(x0, Y(g[CN][1980]), 24, ACC)
    k.t(x0 + 36, yl - 90, 'China in 1980:', 80, 700, PAPER); k.t(x0 + 36, yl, c0(g[CN][1980]), 80, 700, PAPER); k.rule(yb, x0, x1, 6, INK2)
    for y in (1980, 1990, 2000, 2010, 2025): k.t(X(y), yb + 98, str(y), 80, 400, INK2, 'm')
    k.save('CARD.png')

def pages(d):
    """the words of README.md and ALT.txt carry the numbers of the tables"""
    g = d['gen']; read = lambda n: open(os.path.join(ROOT, n), encoding='utf-8').read()
    R, A = read('README.md'), read('ALT.txt'); cols = (1980, 2000, 2010, 2022, 2023, 2025)
    three = lambda y: g[US][y] + g[EU][y] + g[IN][y]
    for name, f in (('China', lambda y: g[CN][y]), ('America', lambda y: g[US][y]), ('European Union (27)', lambda y: g[EU][y]), ('India', lambda y: g[IN][y]), ('The three together', three), ('World', lambda y: g[WO][y])):
        r = '| %s | %s |' % (name, ' | '.join(c0(f(y)) for y in cols))
        if r not in R: sys.exit('README TABLE DIFFERS: ' + r)
    pp = lambda c: c0(g[c][2025] * 1e9 / d['pop'][c][2025]); nocoal = c0(g[CN][2025] - d['coal'][CN][2025])
    for s in (pp(CN), pp(US), pp(EU), nocoal, c0(d['coal'][CN][2025]), c0(g[US][2005]), c0(g[CN][2005]), '%.1f%%' % (100 * (g[US][2025] / g[US][2005] - 1))):
        if s not in R: sys.exit('README LACKS ' + s)
    for s in [c0(g[c][2025]) for c in (CN, US, EU, IN)] + [c0(g[CN][1980]), c0(three(2025))]:
        if s not in A: sys.exit('ALT LACKS ' + s)

if __name__ == '__main__':
    if sys.argv[1:] not in ([], ['--check']): sys.exit(__doc__)
    d = load(); T = tables(d); T['second_count.tsv'] = second(d)
    if sys.argv[1:]:
        for k, v in T.items():
            if open(os.path.join(TAB, k), encoding='utf-8').read() != v: sys.exit('TABLE DIFFERS: ' + k)
        pages(d); print('OK: %d tables the same, every second count agrees, README and ALT carry the same numbers' % len(T))
    else:
        for k, v in T.items(): open(os.path.join(TAB, k), 'w', encoding='utf-8').write(v)
        card(d); print('written')
