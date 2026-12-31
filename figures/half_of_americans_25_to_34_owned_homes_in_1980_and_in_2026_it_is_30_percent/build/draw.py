#!/usr/bin/env python3
"""python3 build/draw.py [OUT_FOLDER] : draws CARD.png and SPARE.png from tables/ (needs Pillow), and the three small previews. OUT_FOLDER is this folder when it isn't given."""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = sys.argv[1] if len(sys.argv) > 1 else ROOT
PAPER, INK, INK2, MUTE, LINE, ACC, BLUE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#275a82'
W, L, R = 3000, 135, 2865
rows = lambda n: [r for r in csv.DictReader(open(f'{ROOT}/tables/{n}', encoding='utf-8'), delimiter='\t') if not r.get('file', '').startswith('American')]
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, kicker, title, sub):
        s.im = Image.new('RGB', (W, 3700), PAPER); s.d = ImageDraw.Draw(s.im); x = L
        for ch in kicker: s.d.text((x, 105), ch, font=font('i', 72, 600), fill=MUTE); x += s.d.textlength(ch, font=font('i', 72, 600)) + 8
        assert x < R; s.rule(218); z = 230
        while max(s.d.textlength(q, font=font('n', z, 650)) for q in title) > R - L: z -= 2
        for k, q in enumerate(title): s.t(L, 280 + k * int(z * 1.07), q, z, wt=650, k='n')
        s.y = 280 + len(title) * int(z * 1.07) + 45; s.t(L, s.y, sub, 90, INK2)
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def t(s, x, y, q, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), q, font=f, anchor=a); assert b[0] >= L - 6 and b[2] <= R + 2, ('past the margin', q, b); s.d.text((x, y), q, font=f, fill=col, anchor=a); return b
    def foot(s, y, bold, small):
        s.rule(y); s.t(L, y + 42, bold, 84, wt=600); y += 160
        for q in small: b = s.t(L, y, q, 72, MUTE); y += 97
        s.im = s.im.crop((0, 0, W, int(b[3]) + 90))
    def save(s, n): assert s.im.size[1] <= 1.2 * W, s.im.size; s.im.save(os.path.join(OUT, n), optimize=True); print(n, s.im.size)
def card():
    r = rows('1_owners_by_age_1980_2026.tsv'); c = Card('WHO OWNS A HOME IN THE UNITED STATES, 1980 TO 2026', ['Half of Americans 25 to 34', 'owned homes in 1980. 2026: 30%'], 'Homeowners as a share of people that age')
    X0, X1, Y1, Y0 = 350, 2190, c.y + 270, 2790; x = lambda q: X0 + (q - 1980) * (X1 - X0) / 46; y = lambda p: Y0 - p * (Y0 - Y1) / 80
    for p in (0, 20, 40, 60, 80): c.d.rectangle([X0, y(p) - 2, X1, y(p) + 1], fill=LINE); c.t(X0 - 30, y(p), f'{p}%', 78, MUTE, a='rm')
    for q in (1980, 1990, 2000, 2010, 2026): b = q in (1980, 2026); c.t(x(q), Y0 + 46, str(q), 80, INK if b else MUTE, 700 if b else 400, 'ma')
    for col, key, n1, n2 in ((BLUE, 'percent_owners_65_and_older', '65 and', 'older'), (ACC, 'percent_owners_25_to_34', '25 to 34', '')):
        p = [(x(int(q['year'])), y(float(q[key]))) for q in r]; c.d.line(p, fill=col, width=20, joint='curve')
        for a, b in p: c.d.ellipse([a - 9, b - 9, a + 9, b + 9], fill=col)
        for a, b in (p[0], p[-1]): c.d.ellipse([a - 27, b - 27, a + 27, b + 27], fill=col)
        v0, v1 = float(r[0][key]), float(r[-1][key]); up = key.endswith('older')
        at = (p[0][0] + 5, p[0][1] + (38 if up else -45)); an = 'la' if up else 'ls'; b = c.d.textbbox(at, f'{v0:.0f}%', font=font('i', 112, 700), anchor=an); c.d.rectangle([X0, b[1] - 6, b[2] + 22, b[3] + 6], fill=PAPER)   # no grid line behind the number
        c.d.ellipse([p[0][0] - 27, p[0][1] - 27, p[0][0] + 27, p[0][1] + 27], fill=col); c.t(*at, f'{v0:.0f}%', 112, col, 700, an)
        c.t(X1 + 70, p[-1][1] - 28, f'{v1:.0f}%', 175, col, 700, 'lm'); c.t(X1 + 70, p[-1][1] + 118, 'age 65 and up' if up else 'age 25 to 34', 88, col, 700, 'lm')
    lo = min(r, key=lambda q: float(q['percent_owners_25_to_34'])); a, b = x(int(lo['year'])), y(float(lo['percent_owners_25_to_34'])); assert lo['year'] == '2016'
    c.d.ellipse([a - 20, b - 20, a + 20, b + 20], fill=ACC); c.t(a, b + 48, f"2016, the low: {float(lo['percent_owners_25_to_34']):.0f}%", 78, INK2, 600, 'ma')
    c.foot(2950, 'The gap was 15 points in 1980. In 2026 it is 45.', ['Owner: heads the household in an owned home, or is the spouse.', 'Group quarters left out in 1980 and 1990. The lines run straight through', '1981-1989 and 1991-1993. Source: Census Bureau, 1980 and 1990', 'census, then the yearly March survey.'])
    g = [float(q['percent_owners_65_and_older']) - float(q['percent_owners_25_to_34']) for q in (r[0], r[-1])]; assert [round(v) for v in g] == [15, 45], g
    c.save('CARD.png')
def spare():
    r = rows('2_where_people_25_to_34_live.tsv'); c = Card('AMERICANS 25 TO 34, OUT OF EVERY 100', ['In 1980, 51 of 100 owned', 'their home. In 2026, 30 do'], 'Each square is one person of 100'); S, G = 92, 16
    for k, q in enumerate((r[0], r[-1])):
        own, rent = round(float(q['percent_own'])), round(float(q['percent_rent'])); rest = 100 - own - rent; x0 = L + k * 1440; y0 = c.y + 330; c.t(x0, c.y + 185, q['year'], 120, wt=700)
        for i in range(100): col = ACC if i < own else ('#77736a' if i < own + rent else '#cfc8b8'); a, b = x0 + (i % 10) * (S + G) , y0 + (i // 10) * (S + G); c.d.rectangle([a, b, a + S, b + S], fill=col)
        for j, (n, s, col) in enumerate(((own, 'own their home', ACC), (rent, 'rent their home', '#77736a'), (rest, 'neither', '#8d8670'))): b = c.t(x0, y0 + 1130 + j * 140, str(n), 124, col, 700); c.t(x0 + 175, y0 + 1158 + j * 140, s, 88, INK, 600)
    c.foot(y0 + 1610, 'Neither: they live with parents, a partner, relatives or roommates.', ['Own and rent count the head of the household and the spouse.', 'The 1980 count leaves out group quarters. Shares are rounded.', 'Source: Census Bureau, census of 1980 and the March survey of 2026.']); c.save('SPARE.png')
card(); spare()
im = Image.open(os.path.join(OUT, 'CARD.png'))
for w in (390, 430, 1000): im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS).save(os.path.join(OUT, f'preview{w}.png'), optimize=True)
