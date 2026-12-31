"""Draws the card from tables/papers_by_journal.tsv: python3 -IB build/draw.py OUT.png"""
import csv, functools, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'Nature journals ran 207 papers with numbers matching a random number generator'
BELOW = 'Blacklight, which screens science papers for errors, lists 500 of them. Here they are by journal. Orange: Nature and the journals that carry its name.'
FOOT = 'Blacklight says of the matches: "we make no claims about intent." Journals that require authors to publish their source data, such as Nature Communications, appear most often. Source: blacklight.science, list as updated December 18, 2026.'
OTHER_NATURE, REST = 'other journals with Nature in their name', 'all other journals'
# the bar in the table, its words on the card, orange or not
BARS = [('Nature Communications', 'Nature Communications', True), ('Nature', 'Nature', True),
        (OTHER_NATURE, '{n} other Nature journals, among them Nature Aging with the Alzheimer’s study', True),
        *((j, j, False) for j in ('PLOS One', 'PeerJ', 'Communications Biology', 'Scientific Reports', 'Frontiers in Medicine', 'Frontiers in Psychology', 'Frontiers in Public Health')),
        (REST, '{n} other journals, each with {most} papers or fewer', False)]


@functools.lru_cache(64)
def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build'/'fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def serif(size, weight=650):
    return font('newsreader.woff2', size, weight, 72)


def bars():
    """(words, papers, orange) for each bar"""
    with (ROOT/'tables'/'papers_by_journal.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    out = []
    for key, words, on in BARS:
        n = [int(r['papers']) for r in rows if r['bar_on_the_picture'] == key]
        out.append((words.format(n=len(n), most=max(n)), sum(n), on))
    assert sum(n for _, n, _ in out) == sum(int(r['papers']) for r in rows), 'a journal is in no bar'
    return out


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


def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, width)
    if len(best) > 1:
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

    B = bars()
    bh, step, lab = 44, 16, 48
    text(TOP, serif(104), INK, 1.08)
    y += 16
    text(BELOW, inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    fv = inter(lab+4, 700)
    room = max(fv.getlength(str(n)) for _, n, _ in B)+30
    most = max(n for _, n, _ in B)
    for words, n, on in B:
        text(words, inter(lab, 600 if on else 500), ACCT if on else INK, 1.25)
        w = max(4, (CW-room)*n/most)
        y += 4
        d.rectangle([M, y, M+w, y+bh], fill=ACC if on else INK2)
        d.text((M+w+22, y+bh/2), str(n), font=fv, fill=INK, anchor='lm')
        y += bh+step
    rule()
    y += 22
    text(FOOT, inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y+66))


def short():
    return 'Bars, one for each journal or group of journals, papers on Blacklight\'s list of 500. Orange: '+', '.join(f'{w.split(", among")[0]} {n}' for w, n, on in bars() if on)+'. Gray: '+', '.join(f'{w.split(", each")[0]} {n}' for w, n, on in bars() if not on)+'.'


def alt():
    return '\n'.join([TOP+'.', BELOW, *(f'{w}: {n}'+(' (orange)' if on else '') for w, n, on in bars()), FOOT])+'\n'


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    picture().save(sys.argv[1])
