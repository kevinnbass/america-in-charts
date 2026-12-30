#!/usr/bin/env python3
"""make.py : tables (./tables) and the card (../out/CARD.png) from ./source. make.py --check : rebuilds both in memory, compares, and holds every number of the text against the files."""
import json, os, sys
from PIL import Image, ImageChops, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); CHECK = '--check' in sys.argv[1:]; OUT = os.path.join(H, '..', 'out')
J = lambda n: json.load(open(os.path.join(H, 'source', n + '.json')))
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M = 3000, 135; r0 = lambda q: str(int(q + .5)); ok = lambda v: v is not None and v <= 100   # 888888 and 333333 are the CDC's marks for 'no number'
def die(c, t):
    print('PASS' if c else 'FAIL', t); c or sys.exit(1)
def table(n, head, rows):
    s = '\t'.join(map(str, head)) + '\n' + ''.join('\t'.join(str(c) for c in r) + '\n' for r in rows); p = os.path.join(H, 'tables', n)
    if CHECK: die(open(p).read() == s, n)
    else: open(p, 'w').write(s)
# ---- tables
nat = {}
for x in J('yo_H26_US_sex'): nat[x['GenderDescription'], x['Year']] = (x['MainValue'], x['LowConfidenceInterval'], x['HighConfidenceInterval'], x['SampleSize'])
YR = sorted({y for _, y in nat})
table('1_us_by_sex_1999_2025.tsv', ['sex', 'year', 'percent', 'low95', 'high95', 'students_asked'], [(s, y) + nat[s, y] for s in ('Female', 'Male', 'Total') for y in YR])
st = {}
for x in J('yo_H26_states_sex'):
    if ok(x['MainValue']): st.setdefault((x['GenderDescription'], x['LocationDesc']), {})[x['Year']] = x['MainValue']
table('2_states_girls.tsv', ['state'] + YR, [(k[1],) + tuple(v.get(y, '') for y in YR) for k, v in sorted(st.items()) if k[0] == 'Female'])
gr = {}
for x in J('yo_H26_US_sex_grade'): gr.setdefault((x['GenderDescription'], x['GradeDesc']), {})[x['Year']] = x['MainValue']
G = ('9th', '10th', '11th', '12th'); table('3_grades.tsv', ['sex', 'grade'] + YR, [(s, g) + tuple(gr[s, g][y] for y in YR) for s in ('Female', 'Male') for g in G])
old = {int(x['year']): float(x['estimate']) for x in J('nchs_suicide_9j2v') if x['stub_label'] == 'Female: 15-19 years' and x.get('estimate')}
new = {int(x['time_period']): float(x['estimate']) for x in J('dqs_suicide_all') if x['subgroup'] == 'Female: 15-19 years'}
table('4_suicide_girls_15_19.tsv', ['year', 'deaths_per_100000', 'file'], [(y, v, '9j2v-jamp') for y, v in sorted(old.items())] + [(y, v, 'w26f-tf3h') for y, v in sorted(new.items()) if y > 2018])
# ---- claims
g = {y: nat['Female', y][0] for y in YR}; b = {y: nat['Male', y][0] for y in YR}; both = {k[1]: (v[2011], v[2021]) for k, v in st.items() if k[0] == 'Female' and 2011 in v and 2021 in v}
if CHECK:
    die(all(33 < g[y] < 37 for y in YR if y <= 2011), '1999 to 2011: every survey between 33 and 37 percent')
    seq = [g[y] for y in YR if 2011 <= y <= 2021]; die(seq == sorted(seq) and len(set(seq)) == 6, 'up in every survey from 2011 to 2021: ' + str([r0(q) for q in seq]))
    share = (g[2019] - g[2011]) / (g[2021] - g[2011]); die(.5 <= share < .55, f'share of the rise before Covid {share:.3f}')
    die(r0(b[2011]) == r0(b[2017]) == '21' and r0(b[2019]) == '27' and r0(b[2021]) == '29', 'boys 21 (2011), 21 (2017), 27 (2019), 29 (2021)')
    die(len(both) == 39 and min(q - p for p, q in both.values()) > 11, f'{len(both)} states, all up, smallest rise {min(q - p for p, q in both.values()):.2f}')
    se = lambda y: (nat['Female', y][2] - nat['Female', y][1]) / 3.92; z = {y: (g[2025] - g[y]) / (se(2025) ** 2 + se(y) ** 2) ** .5 for y in YR if y <= 2017}
    die(r0(g[2025]) == '43' and all(z[y] > 1.96 for y in z if y <= 2011) and z[2017] < 1.96, f'2025: 43, clearly above every survey from 1999 to 2011 (smallest z {min(z[y] for y in z if y <= 2011):.2f}), not clearly above 2017 (z {z[2017]:.2f})')
    die(old[2018] == new[2018] and old[2011] == 3.5 and old[2017] == 5.4 and new[2024] == 5.4 == max({**old, **new}.values()) and min(old) == 1950, 'deaths 3.5 (2011), 5.4 (2017), 5.4 (2024), none higher; the two files agree in 2018')
    c = [x for x in J('svam_XX_H25') if x['race'] == x['grade'] == 'Total' and x['sex'] in ('Female', 'Male')]; die(len(c) == 20 and all(abs(float(x['greater_risk_data_value']) - nat[x['sex'], int(x['year'])][0]) < .01 for x in c), 'second CDC file (svam-8dhg) gives the same 1999 to 2017')
    c = [x for x in J('nu3s_all') if x['area'] == 'United States' and 'hopeless' in x['question'] and x['demographics_value'] in ('Female', 'Male')]; die(len(c) == 6 and all(abs(float(x['percent']) - nat[x['demographics_value'], int(x['year'])][0]) < .06 for x in c), 'third CDC file (nu3s-3dwd) gives the same 2019 to 2023')
    # ---- the text: every line with a number is written again from the files; no other line may hold one
    w = lambda v: r0(v) + '%'; up = min(q - p for p, q in both.values()); top = max({**old, **new}.values())
    want = ['From 1999 to 2011, about 1 girl in 3 said yes.', 'That barely moved in 12 years.'] + [f'{y}: {w(g[y])}.' for y in YR if 2011 <= y <= 2021]
    want += [f'For boys, it was {w(b[2011])} in 2011 and still {w(b[2017])} in 2017.', f'By 2019 it was {w(b[2019])}, and by 2021 it was {w(b[2021])}.', f'{len(both)} states have numbers for girls in both 2011 and 2021.', f'It went up in all {len(both)}, by at least {int(up)} points.']
    want += [f'In 2011, {old[2011]} of every 100,000 girls aged 15 to 19 died by suicide [2].', f'By 2017, before Covid, it was {old[2017]}.', f'In 2024 it was {new[2024]} again [3].', f'Those CDC tables go back to {min(old)}.', f'In the newest survey, from {max(YR)}, {w(g[max(YR)])} of girls said yes [1].'] + ['That is far better than 2021.'] * (g[2025] + 10 < g[2021]) + ['It is still worse than every survey from 1999 to 2011.']
    body = open(os.path.join(H, '..', 'out', '1_TEXT__post_this.txt'), encoding='utf-8').read().split('References')[0]
    lines = lambda s: [l for l in s.splitlines() if any(c.isdigit() for c in l.replace('[1]', ''))]
    die(lines(body) == want, f'the text: {len(want)} lines with numbers, each the same as the files give')
    die(all(lines(body.replace(l, l.replace(c, str((int(c) + 1) % 10), 1), 1)) != want for l in want for c in [next(c for c in l if c.isdigit())]), 'control: one changed digit in any of these lines is caught')
# ---- card
def F(k, s, w):
    f = ImageFont.truetype(os.path.join(H, 'fonts', k + '.woff2'), s); f.set_variation_by_axes([w, 72] if k == 'newsreader' else [32 if s > 60 else 14, w]); return f
inter = lambda s, w=400: F('inter', s, w)
def wrap(d, t, f, w):
    L = ['']
    for x in t.split():
        c = (L[-1] + ' ' + x).strip()
        if d.textlength(c, font=f) <= w: L[-1] = c
        else: L.append(x)
    return L
def card(h, kicker, title, sub, foot):
    im = Image.new('RGB', (W, h), PAPER); d = ImageDraw.Draw(im); f = inter(70, 600); x = M
    for c in kicker.upper(): d.text((x, 105), c, font=f, fill=MUTED); x += d.textlength(c, font=f) + 7
    d.rectangle((M, 215, W - M, 218), fill=LINE); y = 262; f = F('newsreader', 190, 650)
    for l in wrap(d, title, f, W - 2 * M): d.text((M, y), l, font=f, fill=INK); y += 200
    y += 38; f = inter(84, 500)
    for l in wrap(d, sub, f, W - 2 * M): d.text((M, y), l, font=f, fill=INK2); y += 108
    f = inter(70, 400); L = wrap(d, foot, f, W - 2 * M); yb = h - 85 - 90 * len(L); d.rectangle((M, yb - 36, W - M, yb - 33), fill=LINE)
    for i, l in enumerate(L): d.text((M, yb + 90 * i), l, font=f, fill=MUTED)
    return im, d, y, yb - 36
def save(im, n):
    p = os.path.join(OUT, n)
    if CHECK: die(ImageChops.difference(im, Image.open(p).convert('RGB')).getbbox() is None, n)
    else: im.save(p, dpi=(300, 300)); print(n, im.size)
def line(d, P, c, w):
    d.line(P, fill=c, width=w, joint='curve')
    for x, y in P: d.ellipse((x - w * 1.35, y - w * 1.35, x + w * 1.35, y + w * 1.35), fill=c, outline=PAPER, width=5)
ASK = 'Percent of high school students who felt so sad or hopeless, almost every day for two weeks or more, that they stopped some usual activities'
SRC = 'Source: CDC, Youth Risk Behavior Survey, 1999 to 2025, every second year. Students are asked about the past 12 months.'
def one():
    im, d, y0, y1 = card(3300, 'High school students, 1999 to 2025', 'Girls got sadder for ten years. Covid came at the end', ASK, SRC)
    base = y1 - 150; top = y0 + 230; sc = (base - top) / 60; l, r = M + 330, W - M - 170; X = lambda y: l + (y - 1999) * (r - l) / 26; Y = lambda q: base - q * sc
    for q in (0, 20, 40, 60):
        d.rectangle((M + 130, Y(q) - 2, W - M, Y(q) + 2), fill=INK if q == 0 else LINE); d.text((M, Y(q)), f'{q}%', font=inter(76, 500), fill=MUTED, anchor='lm')
    x, y = X(2020.2), Y(50)
    while y < base: d.rectangle((x - 3, y, x + 3, min(y + 26, base)), fill=INK); y += 44
    d.text((x - 34, Y(6)), 'Covid, 2020', font=inter(84, 600), fill=INK, anchor='rm')
    for y in (1999, 2003, 2007, 2011, 2015, 2019, 2025): d.text((X(y), base + 28), str(y), font=inter(78, 500), fill=INK2, anchor='ma')
    line(d, [(X(y), Y(b[y])) for y in YR], MUTED, 15); line(d, [(X(y), Y(g[y])) for y in YR], ACC, 24)
    big = lambda s: F('newsreader', s, 650)
    for y, s, dx, dy, a in ((1999, 150, 0, 56, 'mt'), (2011, 190, 70, 56, 'mt'), (2019, 190, -56, -34, 'rs'), (2021, 290, -22, -62, 'rs'), (2025, 190, -34, 56, 'mt')): d.text((X(y) + dx, Y(g[y]) + dy), r0(g[y]) + '%', font=big(s), fill=ACCT, anchor=a)
    d.text((W - M, Y(g[2021]) - 62), 'in 2021', font=big(130), fill=ACCT, anchor='rs')
    for y, dx, dy, a in ((1999, 0, 56, 'mt'), (2011, 0, 56, 'mt'), (2021, 30, -50, 'ls'), (2025, 0, 56, 'mt')): d.text((X(y) + dx, Y(b[y]) + dy), r0(b[y]) + '%', font=big(140), fill=INK2, anchor=a)
    d.text((X(2005), Y(g[2005]) - 105), 'Girls', font=inter(120, 700), fill=ACCT, anchor='mm'); d.text((X(2005), Y(b[2005]) - 95), 'Boys', font=inter(100, 700), fill=INK2, anchor='mm')
    save(im, 'CARD.png')
one()
