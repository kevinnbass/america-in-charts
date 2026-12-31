"""Draws CARD.png and three previews: why names came off one hospital's kidney list."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3000, 3200, 90, 2910
PAPER, INK, SEC, MUTE, RUST, BAR = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#c9c2b2'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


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
        if size < 40:
            raise ValueError('too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')

    K = table('kidney_list_removals')
    n = {r['why the name came off']: int(r['names']) for r in K}
    t(L, 210, f'{n["Died"]} died waiting for a kidney', 230, 640, RUST, serif=True, width=RR-L)
    t(L, 420, 'at one New York hospital', 230, 640, serif=True, width=RR-L)
    t(L, 540, f'Why {sum(n.values()):,} names came off the kidney waiting list of Montefiore in the Bronx, January 2021 to January 2026', 60, 480, SEC, width=RR-L)
    d.line((L, 590, RR, 590), fill=INK, width=4)
    y, x0, top = 640, 1250, max(n.values())
    for r in K:
        lab, v = r['why the name came off'], int(r['names'])
        hot = lab in ('Died', 'Too sick for a transplant')
        big = 118 if lab == 'Died' else 84
        t(x0-34, y+116, lab, 74 if lab == 'Died' else 60, 780 if hot else 520, RUST if hot else INK, 'r', width=x0-34-L)
        x1 = x0+round(v/top*(RR-x0-230))
        d.rectangle((x0, y+30, x1, y+160), fill=RUST if hot else BAR)
        t(x1+26, y+(138 if lab == 'Died' else 124), f'{v:,}', big, 780, RUST if hot else INK)
        y += 190
    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, 'The same hospital signed a contract to treat the patients that Abu Dhabi sends.', 72, 720, width=RR-L)
    y += 116
    for s, c in (('It pays 400% of Medicare’s rate for a hospital stay. No paper links the contract to these deaths.', SEC),
                 ('Montefiore says that it treats U.S. and international patients the same, and that a federal review found no violations.', SEC),
                 ('Its spokesman didn’t say if that review covered the foreign contracts.', SEC),
                 ('Sources: HRSA, waiting list removals by hospital. House Ways and Means, majority staff report of December 29, 2026, pages 61 to 65.', MUTE)):
        y += 70
        t(L, y, s, 52, 480, c, width=RR-L)
    return im.crop((0, 0, W, y+56))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for name, p in pictures():
        p.save(ROOT/name)
        print(name, p.size)
