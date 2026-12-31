"""Draws CARD.png: the price of West Texas oil every second month of 1999 and 2000, from tables/oil.tsv, and the $5 of The Economist, from tables/quotations.tsv.
python3 -IB build/draw.py OUT.png      (needs pillow; the fonts lie in build/fonts)"""
import csv
import re
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'The Economist said oil may be heading for ${five}. It passed $30.'
BELOW = 'West Texas oil, dollars a barrel: the average of every second month. Red is what The Economist wrote.'
FOOT = 'The real average for March 1999 was ${march:.0f}. Dollars are rounded. Sources: World Bank, December 2, 2026; Oil & Gas Journal (${high}); The Economist, March 1999, full copy in the archive of the Campaign Against Sanctions on Iraq.'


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
    for _ in range(10):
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


price = {r['code']: float(r['dollars_a_barrel']) for r in table('oil.tsv')}
said = {r['id']: r['words'] for r in table('quotations.tsv')}
five = int(re.search(r'We may be heading for \$(\d+)\.', said['five'])[1])
high = int(re.search(r'by Oct\. 12, it had reached \$(\d+)/bbl', said['thirty_six'])[1])
bars = []
for r in table('oil.tsv'):
    if r['on_the_card'] == 'yes':
        note = f' (by the 12th it had reached ${high})' if r['code'] == '2000M10' else ''
        bars.append((r['month']+note, price[r['code']], False))
    elif r['code'] == '1999M03':
        bars.append((f'March 1999, The Economist: \u201cWe may be heading for ${five}\u201d', five, True))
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


text(TOP.format(five=five), font('newsreader.woff2', 104, 650, 72), INK, 1.08)
y += 16
text(BELOW, inter(50), INK2, 1.3)
y += 24
rule()
y += 28
fv = inter(52, 700)
room = max(fv.getlength(f'${v:.0f}') for _, v, _ in bars)+30
most = max(v for _, v, _ in bars)
for label, v, red in bars:
    text(label, inter(48, 600 if red else 500), ACCT if red else INK, 1.25)
    y += 4
    w = (CW-room)*v/most
    d.rectangle([M, y, M+w, y+44], fill=ACC if red else INK2)
    d.text((M+w+22, y+22), f'${v:.0f}', font=fv, fill=INK, anchor='lm')
    y += 60
rule()
y += 22
text(FOOT.format(march=price['1999M03'], high=high), inter(48), MUTED, 1.32)
im.crop((0, 0, W, y+66)).save(sys.argv[1])
