"""Draws CARD.png: Canada's rates on American dairy above its yearly limits and the U.S. rate beside them, from tables/rows_of_the_chart.tsv.
python3 -IB build/draw.py OUT.png      (needs pillow; the fonts lie in build/fonts)"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'Past a yearly limit, Canada\u2019s tariff on American butter is {butter}%'
BELOW = 'Canada\u2019s regular 2027 rates on American dairy above its yearly limits. Last bar: the U.S. rate that Canada\u2019s prime minister calls "entirely unjustified".'
FOOT = ('Up to the limit, American butter enters free. Canada added the surtax in September 2026, in response to U.S. tariffs; some uses are exempt, and butter isn\u2019t on its list. '
        'All {n} regular rates for dairy above the limits in the tariff\u2019s chapter 4: {low}% to {high}%, but {whey}% for American powdered whey. '
        'Sources: Canada Border Services Agency, Customs Tariff 2027, chapter 4; Canada Gazette, September 23, 2026; Mark Carney on X, December 31, 2026.')


def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur+' '+w).strip()
        if f.getlength(t) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    return out+[cur]


def even(text, f):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, CW)
    lo, hi = CW*.5, CW
    for _ in range(10 if len(best) > 1 else 0):
        mid = (lo+hi)/2
        q = wrap(text, f, mid)
        if len(q) <= len(best) and max(f.getlength(x) for x in q) <= mid:
            hi, best = mid, q
        else:
            lo = mid
    return best


def table(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


rows = table('rows_of_the_chart.tsv')
rate = {r['goods']: r['percent'] for r in rows}
every = sorted((r['percent_for_american_goods'] for r in table('dairy_above_the_limits.tsv')), key=float)
im = Image.new('RGB', (W, 9000), PAPER)
d = ImageDraw.Draw(im)
y = 78


def text(t, f, fill, lh):
    global y
    for x in even(t, f):
        d.text((M, y), x, font=f, fill=fill)
        y += round(f.size*lh)


def rule():
    global y
    d.rectangle([M, y, W-M, y+3], fill=LINE)
    y += 4


text(TOP.format(butter=rate['Butter']), font('newsreader.woff2', 104, 650, 72), INK, 1.08)
y += 16
text(BELOW, inter(50), INK2, 1.3)
y += 24
rule()
y += 28
fv = inter(58, 700)
room = max(fv.getlength(r['percent']+'%') for r in rows)+30
most = max(float(r['percent']) for r in rows)
for r in rows:
    red = r['goods'] == 'Butter'
    more = f" ({r['surtax_percent']}% surtax on top)" if r['surtax_percent'] not in ('', '0') else ''
    text(r['goods']+more, inter(54, 600 if red else 500), ACCT if red else INK, 1.25)
    y += 4
    w = (CW-room)*float(r['percent'])/most
    d.rectangle([M, y, M+w, y+74], fill=ACC if red else INK2)
    d.text((M+w+22, y+37), r['percent']+'%', font=fv, fill=INK, anchor='lm')
    y += 108
rule()
y += 22
text(FOOT.format(n=len(every), low=every[1], high=every[-1], whey=every[0]), inter(48), MUTED, 1.32)
im.crop((0, 0, W, y+66)).save(sys.argv[1])
