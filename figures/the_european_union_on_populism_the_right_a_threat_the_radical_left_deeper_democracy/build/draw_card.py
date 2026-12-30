"""Draws CARD.png and three previews: what four studies paid for by the European Union say of populism on the right and on the radical left."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#e1dcd0', '#b23a14', '#2b4a6f'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    S = {r['study']: r for r in table('the_four_studies')}

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, y, x2=2420):
        y = int(y)
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            k = (x2-L-60)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((L, y, x2, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, x2-3, y+h-3), fill='white')
        im.paste(z, (L+30, y+22))
        return y+h

    def euros(n):
        return '€'+format(round(float(S[n]['EU contribution in euros'])), ',')

    def pay(n, top, bottom, size, c=RUST):
        mid, r = (top+bottom)/2, S[n]
        t(2490, mid+size*.12, euros(n), size, 700, c, serif=True, width=RR-2490)
        t(2490, mid+size*.12+76, 'from the EU, '+r['start'][:4]+' to '+r['end'][:4], 54, 500, SEC)

    t(L, 200, 'The European Union on populism:', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'right a “threat”, left “deeper democracy”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'Four studies that the EU pays or paid for, in the words on the EU’s own website. Rust: the right. Blue: the radical left.', 62, 450, SEC, width=RR-L)
    d.line((L, 576, RR, 576), fill=INK, width=4)
    t(L, 684, '1  Three studies of the right: “threat”, “threat”, “threat”', 80, 780, width=RR-L)
    y = 718
    for n, lab, size in (('POPREBEL', 'Populism in Central and Eastern Europe. From the study’s report', 200),
                         ('LOSS', 'Why people in five countries support socially conservative politics', 160),
                         ('CHILDCIPH', 'Movements for “traditional family values” in Germany and Russia', 160)):
        t(L, y+58, lab, 54, 600, SEC)
        y0 = y+82
        y = crop(n.lower(), y0)
        pay(n, y0, y, size)
        if n == 'POPREBEL':
            t(L, y+70, 'The same report on whom the work is for', 54, 600, SEC)
            y = crop('poprebel_aim', y+94, RR)
        y += 20
    y += 26
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  One study of the radical left: “calls for deeper democracy”', 80, 780, BLUE, width=RR-L)
    t(L, y+194, 'Four parties in France, Belgium, Spain and Northern Ireland', 54, 600, SEC)
    y0 = y+218
    y = crop('eulesov', y0)
    pay('EuLeSov', y0, y, 160, BLUE)
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '3  How often “threat” or “threaten” stands on the page quoted', 80, 780, width=RR-L)
    y += 128
    for n, r in S.items():
        c = BLUE if n == 'EuLeSov' else RUST
        t(L, y+66, r['looks at'], 58, 600)
        t(1640, y+66, r['where the quoted words stand'], 54, 450, SEC)
        k = r['"threat" on that page']
        t(RR, y+70, k+(' time' if k == '1' else ' times'), 72, 800, c, a='r')
        y += 92
        if n != 'EuLeSov':
            d.line((L, y, RR, y), fill=RULE, width=3)
    y += 26
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The EU pays for a study of the left, too. These are four studies found by search, not all of them. The one on the left began in May 2026.', SEC),
                   ('Researchers wrote the report and the summaries, not the EU. The first quotation speaks of all populism, the right-wing kind in particular.', SEC),
                   ('Sources: European Commission, CORDIS, projects 822682, 864687, 101025755 and 101198960, saved on Dec. 30, 2026. The marks are ours.', MUTE)):
        y += 70
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
