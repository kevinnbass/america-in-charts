"""Draws CARD.png from tables/journals.tsv: python3 -IB build/draw.py OUT.png"""
import csv, functools, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = '{journals} journals published data that matches a random number generator'
BELOW = 'The {papers} papers that two AI-assisted reviews flagged, by the journal that published them'
FOOT = """A match is a flag, not proof: some may be placeholders or simulations the paper didn't describe. Journals that make authors publish their data, such as Nature Communications, turn up most.
Source: lists of Blacklight and the Metascience Observatory as of Dec. 31, 2026, joined. Preprint servers left out."""


@functools.lru_cache(64)
def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def serif(size, weight=650):
    return font('newsreader.woff2', size, weight, 72)


def words():
    """title, line below it, and (label, papers, printed, the orange one) for each bar"""
    with (ROOT/'tables'/'journals.tsv').open(encoding='utf-8', newline='') as f:
        rows = [(r['journal'], int(r['flagged_papers'])) for r in csv.DictReader(f, delimiter='\t')]
    big, small = [r for r in rows if r[1] >= 10], [n for _, n in rows if n < 10]
    bars = [(j, n, f'{n} papers' if i == 0 else str(n), False) for i, (j, n) in enumerate(big)]
    bars.append((f'{len(small)} other journals, {min(small)} to {max(small)} papers each', sum(small), f'{sum(small)} papers', True))
    return TOP.format(journals=len(rows)), BELOW.format(papers=sum(n for _, n in rows)), bars


def wrap(text, f, width):
    out = []
    for para in text.split('\n'):
        cur = ''
        for w in para.split():
            t = (cur+' '+w).strip()
            if f.getlength(t) <= width:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, width)
    if len(best) > 1 and '\n' not in text:
        lo, hi = width*.5, width
        for _ in range(10):
            mid = (lo+hi)/2
            q = wrap(text, f, mid)
            if len(q) <= len(best) and max(map(f.getlength, q)) <= mid:
                hi, best = mid, q
            else:
                lo = mid
    return best


def picture():
    im = Image.new('RGB', (W, 9000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f, CW):
            d.text((M, y), l, font=f, fill=fill)
            y += round(f.size*lh)

    def rule():
        nonlocal y
        d.rectangle([M, y, W-M, y+3], fill=LINE)
        y += 4

    top, below, bars = words()
    bh, step, lab = 44, 16, 48
    text(top, serif(104), INK, 1.08)
    y += 16
    text(below, inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    fv = inter(lab+4, 700)
    room = max(fv.getlength(shown) for _, _, shown, _ in bars)+30
    most = max(n for _, n, _, _ in bars)
    for label, n, shown, on in bars:
        text(label, inter(lab, 600 if on else 500), ACCT if on else INK, 1.25)
        w = max(4, (CW-room)*n/most)
        y += 4
        d.rectangle([M, y, M+w, y+bh], fill=ACC if on else INK2)
        d.text((M+w+22, y+bh/2), shown, font=fv, fill=INK, anchor='lm')
        y += bh+step
    rule()
    y += 22
    text(FOOT, inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y+66))


def alt():
    top, below, bars = words()
    return '\n'.join([top+'.', below+'.', *(f'{label}: {n}'+(' (orange)' if on else '') for label, n, _, on in bars), FOOT])+'\n'


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    picture().save(sys.argv[1])
