"""Draws CARD.png and three previews: a grant's own words cut out of its public page, and whom 424 State Department grants name as their audience."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREY = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#e1dcd0', '#b23a14', '#b9b2a2'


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

    q = table('quotations')[0]
    grants = table('the_424_grants')
    counted = {r['what'].split(':')[0]: int(r['grants']) for r in table('what_was_counted') if r['where'] == 'right before'}
    n = len(grants)
    dollars = '$'+format(int(float(q['sum awarded'].strip('$').replace(',', ''))), ',')
    need('HAWKISH CONSERVATIVE AUDIENCES' in q['exact words'], 'the words')
    t(L, 206, 'A US embassy grant to work on', 236, 600, serif=True, width=RR-L)
    t(L, 446, '“hawkish conservative audiences”', 236, 600, RUST, serif=True, width=RR-L)
    t(L, 566, 'U.S. Embassy London, September 16, 2024, under Joe Biden. A tour on climate technology, for the United Kingdom.', 62, 450, SEC, width=RR-L)
    d.line((L, 614, RR, 614), fill=INK, width=4)
    t(L, 716, '1  The grant’s own words, cut out of its public page', 72, 780)
    cw = 2420
    with Image.open(ROOT/'build/crops/aim.png') as z:
        z = z.convert('RGB')
        z = z.resize((cw-60, round(z.height*(cw-60)/z.width)), Image.Resampling.LANCZOS)
    y = 760
    d.rectangle((L, y, L+cw, y+z.height+60), fill='#bdb6a6')
    d.rectangle((L+3, y+3, L+cw-3, y+z.height+57), fill=z.getpixel((2, 2)))
    im.paste(z, (L+30, y+30))
    x, y1 = L+cw+80, y+230
    t(x, y1, dollars, 270, 700, serif=True, width=RR-x)
    for k, (s, wt, col) in enumerate((('awarded to the Meridian', 640, INK), ('International Center', 640, INK), ('in Washington', 640, INK), ('', 0, INK), (f'Paid out in the record: {q["sum paid in the record"].replace(".00", "")}.', 450, SEC),
                                      ('It doesn’t say if the tour', 450, SEC), ('took place.', 450, SEC))):
        if s:
            t(x, y1+112+k*76, s, 62, wt, col, width=RR-x)
    y += z.height+60+56
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+110, f'2  {n} State Department grants talk about their audience. One names a political side.', 84, 780, width=RR-L)
    y += 156
    cols, rows, step = 53, 8, (RR-L+12)/53
    need(cols*rows == n, 'squares')
    side = step-12
    for i in range(n):
        r, c = divmod(i, cols)
        last = i == n-1
        x1, y1 = L+c*step, y+r*step
        d.rectangle((x1, y1, x1+side, y1+side), fill=RUST if last else '#d8d2c4')
    y += rows*step
    t(L, y+56, 'One square is one grant.', 52, 500, SEC)
    t(RR, y+56, 'This one: conservatives.', 56, 780, RUST, 'r')
    y += 100
    t(L, y+72, 'Who stands right before the word “audience” or “audiences”', 60, 700)
    t(RR, y+72, 'number of grants', 50, 450, MUTE, 'r')
    y += 100
    names = [('One country or region', 'people of one country or place, like “Czech”'), ('Young people', '“youth”, “young”, “younger”, “student”'), ('Underserved people', '“underserved”'), ('Rural people', '“rural”'),
             ('Professionals', '“professional”'), ('Apolitical people', '“apolitical”, for an online museum in the country of Georgia'), ('Conservatives', '“hawkish conservative”'), ('Liberals', '“liberal”'), ('Progressives', '“progressive”'), ('The left', '“left”, “left-wing”, “leftist”')]
    bx, top = 1950, max(counted.values())
    for k, lab in names:
        v, hot = counted[k], k == 'Conservatives'
        t(L, y+62, lab, 58, 780 if hot else 500, RUST if hot else INK, width=bx-L-40)
        if v:
            d.rectangle((bx, y+18, bx+max(12, (RR-bx-130)*v/top), y+68), fill=RUST if hot else GREY)
        t(bx+(max(12, (RR-bx-130)*v/top)+22 if v else 0), y+64, str(v), 62, 780, RUST if hot else INK)
        y += 84
    y += 24
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('It’s a small sum, and one grant proves no pattern. Most of the other grants use different words, like “new”, “diverse” or “target”.', SEC),
                   ('Fiscal years 2015 to 2022 and 2024. The 2023 file was missing; a keyword search of that year at USAspending found no other such grant.', SEC),
                   ('Source: USAspending, grant SUK56024CA0015, '+q['sum awarded']+', read on December 30, 2026. All 424 grants with their addresses on the page.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
