"""Draws CARD.png from tables/reports.tsv: python3 -IB build/draw.py OUT.png (needs Pillow)"""
import csv
import functools
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, RED, RED_TEXT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820        # width, margin, width of the text
BAR, STEP, LABEL = 44, 16, 48    # height of a bar, space under it, size of its label
TOP = 'The Times reported the Soviets finished or nearly finished {all} times'
BELOW = 'What The New York Times reported from November 1917 to November 1919, counted by The New Republic in 1920. In red: reports about Lenin and Trotsky themselves.'
FOOT = 'The Soviets were still in power when the study closed in March 1920. It credits {some} of the {all} reports to sources with some authority. Source: Walter Lippmann and Charles Merz, “A Test of the News,” The New Republic, August 4, 1920, pages 10 and 11.'


def rows(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


@functools.lru_cache(64)
def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight):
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
    if len(best) > 1:
        for _ in range(10):
            mid = (lo+hi)/2
            q = wrap(text, f, mid)
            if len(q) <= len(best) and max(f.getlength(x) for x in q) <= mid:
                hi, best = mid, q
            else:
                lo = mid
    return best


def main(out):
    R = rows('reports.tsv')
    S = {r['sources']: int(r['dispatches']) for r in rows('sources_of_the_reports.tsv')}
    n = {'all': sum(int(r['times']) for r in R), 'some': S['all with some measure of authority']}
    im = Image.new('RGB', (W, 4000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, lh):
        nonlocal y
        for x in even(t, f):
            d.text((M, y), x, font=f, fill=fill)
            y += round(f.size*lh)

    def rule():
        nonlocal y
        d.rectangle([M, y, W-M, y+3], fill=LINE)
        y += 4
    text(TOP.format(**n), font('newsreader.woff2', 104, 650, 72), INK, 1.08)
    y += 16
    text(BELOW, inter(50, 400), INK2, 1.3)
    y += 24
    rule()
    y += 28
    fv = inter(LABEL+4, 700)
    room = max(fv.getlength(r['times']) for r in R)+30
    most = max(int(r['times']) for r in R)
    for r in R:
        red = r['about_lenin_or_trotsky'] == 'yes'
        text(r['report'], inter(LABEL, 600 if red else 500), RED_TEXT if red else INK, 1.25)
        y += 4
        w = (CW-room)*int(r['times'])/most
        d.rectangle([M, y, M+w, y+BAR], fill=RED if red else INK2)
        d.text((M+w+22, y+BAR/2), r['times'], font=fv, fill=INK, anchor='lm')
        y += BAR+STEP
    rule()
    y += 22
    text(FOOT.format(**n), inter(48, 400), MUTED, 1.32)
    im.crop((0, 0, W, y+66)).save(out)


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    main(sys.argv[1])
