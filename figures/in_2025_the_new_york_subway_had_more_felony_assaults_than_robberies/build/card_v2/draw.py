#!/usr/bin/env python3
"""python3 -IB build/card_v2/draw.py OUT.png   draws CARD__v2.png again from tables/ and compares the pixels (needs Pillow with raqm)"""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[2]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820

def table(name): return list(csv.DictReader(open(ROOT / 'tables' / name, encoding='utf-8'), delimiter='\t'))
MTA = table('5_mta_count.tsv')
BARS = [(r['year'], int(r['felony_assaults'])) for r in MTA if r['months'] == 'all']
NOW = next(int(r['felony_assaults']) for r in MTA if r['year'] == '2026' and r['months'] == 'January to November')
POLICE = {r['year']: r['felony_assaults'] for r in table('6_police_file_january_to_september.tsv')}
POLICE_2025 = next(r['felony_assaults'] for r in table('three_counts_2025.tsv') if 'transit jurisdiction' in r['count_of_2025'])
assert [y for y, _ in BARS] == [str(y) for y in range(2019, 2026)] and NOW > max(v for _, v in BARS), 'the headline does not hold'

TOP = 'Subway felony assaults in 2026 already topped every full year since 2019'
BELOW = 'Felony assaults in the New York City subway, by year, in the MTA’s table'
FOOT = (f'The MTA and the NYPD both count attacks on police officers. The NYPD’s own file has {POLICE_2025} for all of 2025. For January to September it has '
        f'{POLICE["2026"]} in 2026 and {POLICE["2025"]} in 2025.\nSource: MTA Major Felonies, downloaded December 30, 2026; NYPD complaint data.')

def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight): return font('inter.woff2', size, min(32, max(14, size)), weight)
def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out
def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, width); lo, hi = width * .5, width
    if len(best) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if len(q) <= len(best) and max(map(f.getlength, q)) <= mid: hi, best = mid, q
            else: lo = mid
    return best

im = Image.new('RGB', (W, 4000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4

text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08); y += 16
text(BELOW, inter(50, 400), INK2, 1.3); y += 24
rule(); y += 28
fv = inter(58, 700); rows = [(l, v, False) for l, v in BARS] + [('2026, January to November only', NOW, True)]
room = max(fv.getlength(str(v)) for _, v, _ in rows) + 30
for label, v, on in rows:
    text(label, inter(54, 600 if on else 500), ACCT if on else INK, 1.25); y += 4; w = (CW - room) * v / NOW
    d.rectangle([M, y, M + w, y + 74], fill=ACC if on else INK2); d.text((M + w + 22, y + 37), str(v), font=fv, fill=INK, anchor='lm'); y += 108
rule(); y += 22
text(FOOT, inter(48, 400), MUTED, 1.32)
im = im.crop((0, 0, W, y + 66))

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
    im.save(sys.argv[1]); card = Image.open(ROOT / 'CARD__v2.png').convert('RGB')
    same = card.size == im.size and ImageChops.difference(card, im).getbbox() is None
    print('card v2: PASS, the same pixels as CARD__v2.png' if same else 'card v2: FAIL, other pixels than CARD__v2.png'); sys.exit(not same)
