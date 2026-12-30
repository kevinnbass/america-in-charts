#!/usr/bin/env python3
"""draw.py OUTDIR : draws the three cards from ../tables (needs Pillow). draw.py --check DIR : draws them in memory and compares every pixel with DIR."""
import csv, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); CHECK = sys.argv[1] == '--check'; OUT = sys.argv[-1]
PAPER, INK, INK2, MUTED, LINE, PANEL, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#9a3e20', '#b9b4a6'
W, M = 3000, 135
def F(kind, size, w):
    f = ImageFont.truetype(os.path.join(HERE, 'fonts', kind + '.woff2'), size)
    f.set_variation_by_axes([w, 72] if kind == 'newsreader' else [32 if size > 60 else 14, w]); return f
def inter(s, w=400): return F('inter', s, w)
def tsv(n): return list(csv.DictReader(open(os.path.join(HERE, '..', 'tables', n), encoding='utf8'), delimiter='\t'))
def r0(q): return str(int(float(q) + .5))
def wrap(d, t, f, w):
    L = ['']
    for x in t.split():
        c = (L[-1] + ' ' + x).strip()
        if d.textlength(c, font=f) <= w: L[-1] = c
        else: L.append(x)
    return L
def card(h, kicker, n, title, sub, foot):
    im = Image.new('RGB', (W, h), PAPER); d = ImageDraw.Draw(im); f = inter(70, 600); x = M
    for c in kicker.upper(): d.text((x, 105), c, font=f, fill=MUTED); x += d.textlength(c, font=f) + 7
    d.rectangle((M, 215, W - M, 218), fill=LINE); y = 262; f = F('newsreader', 208, 650)
    for l in wrap(d, title, f, W - 2 * M): d.text((M, y), l, font=f, fill=INK); y += 212
    y += 38; f = inter(88, 500)
    for l in wrap(d, sub, f, W - 2 * M): d.text((M, y), l, font=f, fill=INK2); y += 112
    f = inter(70, 400); L = wrap(d, foot, f, W - 2 * M); yb = h - 85 - 90 * len(L)
    d.rectangle((M, yb - 36, W - M, yb - 33), fill=LINE)
    for i, l in enumerate(L): d.text((M, yb + 90 * i), l, font=f, fill=MUTED)
    return im, d, y, yb - 36
def save(im, n):
    if CHECK:
        same = ImageChops.difference(im, Image.open(os.path.join(OUT, n)).convert('RGB')).getbbox() is None; print('PASS' if same else 'FAIL', n); same or sys.exit(1); return
    im.save(os.path.join(OUT, n), dpi=(300, 300)); print(n, im.size)

def one():
    r = [(int(x['year']), float(x['marriages_per_1000_people'])) for x in tsv('1_marriage_rate_1867_2023.tsv')]; v = dict(r)
    im, d, y0, y1 = card(3000, 'Marriages in America, 1867 to 2023', 1, 'Americans married more in the Great Depression than they do now', 'Marriages per 1,000 people, every year',
        'Sources: Census Bureau, Historical Statistics and Statistical Abstract; CDC, National Center for Health Statistics (2000 to 2023).')
    base = y1 - 150; top = y0 + 130; sc = (base - top) / 16.4; st = (W - 2 * M) / len(r); X = lambda y: M + (y - 1867) * st; Y = lambda q: base - q * sc
    for y, q in r: d.rectangle((X(y), Y(q), X(y) + st - 4.5, base), fill=INK if y == 1932 else ACC if q < v[1932] else GREY)
    ly = Y(7.9); x = M
    while x < W - M: d.rectangle((x, ly - 3, min(x + 26, W - M), ly + 3), fill=INK); x += 44
    d.rectangle((M, base, W - M, base + 4), fill=INK)
    for y in (1880, 1900, 1920, 1940, 1960, 1980, 2000, 2020): d.text((min(X(y) + st / 2, W - M - 88), base + 24), str(y), font=inter(78, 500), fill=INK2, anchor='ma')
    # labels
    cx = X(1932) + 6; big = F('newsreader', 250, 650)
    bx = X(1878); by = Y(14.9); d.text((bx, by), '7.9', font=big, fill=INK, anchor='ls'); wd = d.textlength('7.9', font=big)
    d.text((bx + wd + 36, by - 92), 'in 1932, the lowest', font=inter(84, 600), fill=INK, anchor='ls'); d.text((bx + wd + 36, by), 'Depression year', font=inter(84, 600), fill=INK, anchor='ls')
    ex = cx; d.line((ex, by + 40, ex, Y(7.9) - 14), fill=INK, width=7); d.polygon([(ex - 20, Y(7.9) - 40), (ex + 20, Y(7.9) - 40), (ex, Y(7.9) - 4)], fill=INK)
    d.text((X(1946) + 60, Y(16.4)), '1946, after the war: 16.4', font=inter(78, 500), fill=INK2, anchor='lt')
    rx = W - M; ry = Y(11.6); d.text((rx, ry), '6.1', font=big, fill=ACCT, anchor='rs'); d.text((rx, ry + 100), 'in 2023', font=inter(84, 600), fill=ACCT, anchor='rs')
    d.text((rx, Y(13.9) - 30), '2003 to 2023: all below 1932', font=inter(84, 600), fill=ACCT, anchor='rs')
    save(im, '1_EVERY_YEAR.png')

def two():
    r = tsv('2_married_by_age_1930_1940_2025.tsv')[1:]
    im, d, y0, y1 = card(3000, 'Married Americans by age', 2, 'At every age under 65, Americans were more married in 1930', 'Percent of each age group who are married',
        'Widowed and divorced people count as not married. Sources: Census of 1930 in Historical Statistics of the United States; American Community Survey 2025.')
    base = y1 - 210; top = y0 + 250; sc = (base - top) / 82; n = len(r); st = (W - 2 * M) / n; X = lambda i: M + st * (i + .5); Y = lambda q: base - q * sc
    A = [(X(i), Y(float(x['married_pct_1930']))) for i, x in enumerate(r)]; B = [(X(i), Y(float(x['married_pct_2025']))) for i, x in enumerate(r)]
    for i, x in enumerate(r):
        a, b = A[i][1], B[i][1]; w = 118; d.rectangle((X(i) - w, a, X(i) - 6, base), fill=INK); d.rectangle((X(i) + 6, b, X(i) + w, base), fill=ACC)
        f = inter(92, 700); d.text((X(i) - w / 2 - 3, a - 22), r0(x['married_pct_1930']), font=f, fill=INK, anchor='ms'); d.text((X(i) + w / 2 + 3, b - 22), r0(x['married_pct_2025']), font=f, fill=ACCT, anchor='ms')
        d.text((X(i), base + 30), x['age'].replace('-', ' to ').replace('65+', '65 and up'), font=inter(74, 600), fill=INK2, anchor='ma')
    d.rectangle((M, base, W - M, base + 4), fill=INK); d.text((W / 2, base + 128), 'Age', font=inter(72, 500), fill=MUTED, anchor='ma')
    x = M; y = y0 + 40
    for c, tc, t in ((INK, INK, '1930, start of the Depression'), (ACC, ACCT, '2025')):
        d.rectangle((x, y, x + 74, y + 74), fill=c); d.text((x + 104, y + 38), t, font=inter(90, 700), fill=tc, anchor='lm'); x += 104 + d.textlength(t, font=inter(90, 700)) + 130
    save(im, '2_EVERY_AGE.png')

GRID = '''AK .. .. .. .. .. .. .. .. .. ME
.. .. .. .. .. .. .. .. .. VT NH
WA ID MT ND MN IL WI MI NY RI MA
OR NV WY SD IA IN OH PA NJ CT ..
CA UT CO NE MO KY WV VA MD DE ..
.. AZ NM KS AR TN NC SC DC .. ..
.. .. .. OK LA MS AL GA .. .. ..
HI .. .. TX .. .. .. .. FL .. ..'''
AB = dict(x.split(':') for x in 'AL:Alabama,AK:Alaska,AZ:Arizona,AR:Arkansas,CA:California,CO:Colorado,CT:Connecticut,DE:Delaware,DC:District of Columbia,FL:Florida,GA:Georgia,HI:Hawaii,ID:Idaho,IL:Illinois,IN:Indiana,IA:Iowa,KS:Kansas,KY:Kentucky,LA:Louisiana,ME:Maine,MD:Maryland,MA:Massachusetts,MI:Michigan,MN:Minnesota,MS:Mississippi,MO:Missouri,MT:Montana,NE:Nebraska,NV:Nevada,NH:New Hampshire,NJ:New Jersey,NM:New Mexico,NY:New York,NC:North Carolina,ND:North Dakota,OH:Ohio,OK:Oklahoma,OR:Oregon,PA:Pennsylvania,RI:Rhode Island,SC:South Carolina,SD:South Dakota,TN:Tennessee,TX:Texas,UT:Utah,VT:Vermont,VA:Virginia,WA:Washington,WV:West Virginia,WI:Wisconsin,WY:Wyoming'.split(','))
def three():
    v = {x['state']: float(x['married_pct_25_34_2025']) for x in tsv('4_states.tsv')}
    us = [x for x in tsv('3_married_25_34_1890_2025.tsv') if x['year'] in ('1930', '2025')]; nat = {x['year']: float(x['married_pct_25_34']) for x in us}
    im, d, y0, y1 = card(3650, 'Married Americans aged 25 to 34', 3, '1930: 73% of young Americans were married. No state comes close now', 'Percent of people aged 25 to 34 who are married, 2025',
        'Sources: American Community Survey 2025; Census of 1930 in Historical Statistics of the United States.')
    rows = [l.split() for l in GRID.split('\n')]; assert sorted(c for r in rows for c in r if c != '..') == sorted(AB); g = 16; cw = (W - 2 * M + g) / 11; ch = (y1 - 40 - y0 - 40 + g) / 8
    for j, r in enumerate(rows):
        for i, c in enumerate(r):
            if c == '..': continue
            q = v[AB[c]]; x = M + i * cw; y = y0 + 40 + j * ch; w = cw - g; h = ch - g
            d.rectangle((x, y, x + w, y + h), fill=PANEL); d.rectangle((x, y + h * (1 - q / 100), x + w, y + h), fill=ACC)
            ly = y + h * (1 - nat['1930'] / 100); d.rectangle((x, ly - 4, x + w, ly + 4), fill=INK)
            d.text((x + w / 2, ly - 16), c, font=inter(70, 600), fill=INK2, anchor='ms'); d.text((x + w / 2, y + h - 14), r0(q), font=inter(88, 700), fill=INK, anchor='ms')
    x = M + 1 * cw + 30; y = y0 + 44; d.rectangle((x, y + 38, x + 130, y + 46), fill=INK); d.text((x + 160, y + 42), 'Black line: the whole country in 1930, 73%', font=inter(82, 700), fill=INK, anchor='lm')
    d.text((x, y + 160), f"The whole country now: {r0(nat['2025'])}%. Highest state: Idaho, {r0(v['Idaho'])}%", font=inter(82, 600), fill=ACCT, anchor='lm')
    save(im, '3_EVERY_STATE.png')
one(); two(); three()
