"""Draws CARD.png and three previews: five passages cut out of a letter and a report of the House committee, and why names came off one hospital's kidney list."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST, BAR = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#c9c2b2'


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

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            k = (RR-L-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+30
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='white')
        im.paste(z, (L+23, y+15))
        return y+h

    rate = {r['service']: r['rate'].split(' ')[0] for r in table('price_list')}
    K = table('kidney_list_removals')
    n = {r['why the name came off']: int(r['names']) for r in K}
    total = sum(n.values())

    t(L, 200, 'Abu Dhabi got its own transplant rate', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'at a New York hospital', 206, 600, RUST, serif=True)
    t(L, 520, 'Montefiore, a tax-exempt hospital in the Bronx. Signed on October 21, 2019. Renews every year unless one side ends it.', 58, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)
    z = t(L, 790, '“jump the line”', 250, 700, RUST, serif=True)
    t(L+z+44, 690, 'A former financial coordinator', 78, 650, width=RR-L-z-44)
    t(L+z+44, 786, 'for transplants at Montefiore', 78, 650, width=RR-L-z-44)
    y = crop('line', 872)
    t(L, y+66, 'Quoted from The New York Times in the House committee’s letter to Montefiore, January 27, 2026, page 3.', 50, 450, SEC, width=RR-L)
    y += 104
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '1  What Abu Dhabi pays, cut out of the contract’s price list', 70, 780)
    y += 112
    for big, words, name in ((rate['Hospital stay'], 'of Medicare’s rate for a hospital stay', 'stay'),
                             (rate['Acquiring and implanting an organ'], 'of what Montefiore bills for acquiring and implanting an organ', 'organ')):
        z = t(L, y+140, big, 176, 700, RUST, serif=True)
        t(L+z+36, y+140, words, 78, 650, width=RR-L-z-36)
        y = crop(name, y+172)+16
    t(L, y+66, 'DRG is Medicare’s fixed rate for a hospital stay, by diagnosis. The provider is Montefiore.', 50, 450, SEC, width=RR-L)
    y += 104
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  The national transplant network bans contracts with foreign governments for transplants', 70, 780, width=RR-L)
    y = crop('rule', y+122)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    z = t(L, y+94, f'3  {n["Died"]} names came off Montefiore’s kidney list because the patient had died', 70, 780, width=RR-L)
    t(L, y+164, f'Why {total:,} names came off that list, January 2021 to January 2026', 52, 450, SEC)
    y += 190
    x0, top = 1500, max(n.values())
    for r in K:
        lab, v = r['why the name came off'], int(r['names'])
        hot = lab in ('Died', 'Too sick for a transplant')
        t(x0-30, y+56, lab, 56, 750 if hot else 500, RUST if hot else INK, 'r')
        x1 = x0+round(v/top*(RR-x0-160))
        d.rectangle((x0, y+10, x1, y+66), fill=RUST if hot else BAR)
        t(x1+22, y+58, f'{v:,}', 60, 750, RUST if hot else INK)
        y += 78
    y += 22
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The contract covers all care, not only transplants. The report describes one use of it: care after a transplant.', SEC),
                   ('The report names no American who lost an organ through it. No paper links the 198 to the contract.', SEC),
                   ('Montefiore says that it treats U.S. and international patients the same, and that a federal review found no violations.', SEC),
                   ('Sources: House Ways and Means, letter of January 27 and majority staff report of December 29, 2026. HRSA, waiting list removals by hospital.', MUTE)):
        y += 66
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for name, p in pictures():
        p.save(ROOT/name)
        print(name, p.size)
