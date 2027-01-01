"""Draws CARD__v2.png from tables/3_people_and_births_2023.tsv: python3 -IB proof/card_v2.py OUT.png   (needs Pillow)"""
import csv, functools, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
H = Path(__file__).resolve().parent
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820

@functools.lru_cache(256)
def font(name, size, *axes): f = ImageFont.truetype(str(H / 'fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)

def lines(text, f, width):
    """as few lines as fit, and those as even as they get: no single word alone on the last one"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1 and '\n' not in text:
        for _ in range(10):
            mid = (lo + hi) / 2
            try: q = wrap(text, f, mid)
            except ValueError: lo = mid; continue
            if len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= width: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    wide = max(f.getlength(l) for l in out)
    if wide > width: raise ValueError(f'a word is wider than the picture: {max(out, key=len)[:60]}')
    return out

class Card:
    def __init__(s): s.im = Image.new('RGB', (W, 9000), PAPER); s.d = ImageDraw.Draw(s.im); s.y = 78
    def text(s, t, f, fill=INK, lh=1.25):
        for l in lines(t, f, CW): s.d.text((M, s.y), l, font=f, fill=fill); s.y += round(f.size * lh)
    def rule(s, fill=LINE, h=4): s.d.rectangle([M, s.y, W - M, s.y + h - 1], fill=fill); s.y += h

NAMES = {'India': 'India', 'China': 'China', 'United States of America': 'United States', 'Brazil': 'Brazil', 'Russian Federation': 'Russia', 'Mexico': 'Mexico', 'Japan': 'Japan', 'Philippines': 'Philippines', 'Viet Nam': 'Vietnam', 'Iran (Islamic Republic of)': 'Iran'}
R = list(csv.DictReader(open(H / 'tables/3_people_and_births_2023.tsv', encoding='utf-8'), delimiter='\t')); low = [r for r in R if r['under_2.1'] == 'yes']
named = [r for r in low if r['on_the_chart'] == 'named']; people = lambda rows: sum(int(r['people']) for r in rows)
rest = people(low) - people(named)
bars = [(f"{NAMES[r['country_or_area']]}, {r['births_per_woman']} births per woman", f"{int(r['people']) / 1e6:,.0f} million" + (' people' if i == 0 else ''), int(r['people']), i < 3) for i, r in enumerate(named)]
bars.append((f'The other {len(low) - len(named)} together', f'{rest / 1e6:,.0f} million', rest, False))

c = Card(); c.text("The three most populous countries all have too few babies", serif(104), INK, 1.08); c.y += 16
c.text(f'People in 2023 in the {len(low)} countries and territories with fewer than 2.1 births per woman: {people(low) / 1e9:.1f} billion of the world’s {people(R) / 1e9:.1f} billion', inter(50), INK2, 1.3); c.y += 24; c.rule(); c.y += 28
bh, step, lab = (56, 24, 50); fv = inter(lab + 4, 700); room = max(fv.getlength(b[1]) for b in bars) + 30; most = max(b[2] for b in bars)
for label, shown, v, on in bars:
    c.text(label, inter(lab, 600 if on else 500), ACCT if on else INK, 1.25); w = max(4, (CW - room) * v / most); c.y += 4
    c.d.rectangle([M, c.y, M + w, c.y + bh], fill=ACC if on else INK2); c.d.text((M + w + 22, c.y + bh / 2), shown, font=fv, fill=INK, anchor='lm'); c.y += bh + step
c.rule(); c.y += 22; c.text("2.1 is the level that replaces the parents in the long run, without migration.\nSource: United Nations, World Population Prospects 2024. Estimates end in 2023.", inter(48), MUTED, 1.32)
c.im.crop((0, 0, W, c.y + 66)).save(sys.argv[1])
