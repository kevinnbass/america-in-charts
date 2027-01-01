"""Draws CARD.png: both answers of the two votes, from tables/votes.tsv.
python3 -IB build/draw.py OUT.png      (needs pillow; the fonts lie in build/fonts)"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'California voted twice on ending the death penalty. It said no twice.'
BELOW = 'Share of the vote on the two ballot measures to repeal it, November 2012 and November 2016'
FOOT = 'The page used here prints only the \u201cno\u201d share for 2012; {rest} is the rest. Its 2016 figures add up to {total}. Source: California Department of Corrections and Rehabilitation, History of Capital Punishment in California, page saved January 1, 2027.'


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


with (ROOT/'tables/votes.tsv').open(encoding='utf-8', newline='') as f:
    rows = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
share = {(r['year'], r['answer']): r['percent'] for r in rows}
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


text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08)
y += 16
text(BELOW, inter(50), INK2, 1.3)
y += 24
rule()
y += 28
fv = inter(58, 700)
room = max(fv.getlength(r['percent']+'%') for r in rows)+30
most = max(float(r['percent']) for r in rows)
for r in rows:
    red = r['answer'] == 'no'
    meaning = 'No, keep the death penalty' if red else 'Yes, end it'
    text(f"{r['year']}, {r['measure']}: {meaning}", inter(54, 600 if red else 500), ACCT if red else INK, 1.25)
    y += 4
    w = (CW-room)*float(r['percent'])/most
    d.rectangle([M, y, M+w, y+74], fill=ACC if red else INK2)
    d.text((M+w+22, y+37), r['percent']+'%', font=fv, fill=INK, anchor='lm')
    y += 108
rule()
y += 22
total = float(share['2016', 'no'])+float(share['2016', 'yes'])
text(FOOT.format(rest=share['2012', 'yes'], total=f'{total:.1f}'), inter(48), MUTED, 1.32)
im.crop((0, 0, W, y+66)).save(sys.argv[1])
