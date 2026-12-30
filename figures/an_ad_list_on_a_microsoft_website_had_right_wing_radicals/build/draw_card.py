"""Draws CARD.png and three previews: two lines cut out of the ad list, one ad company's shelf for politics with all 43 names, and what it calls the people who read political media."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR, X2 = 3600, 5200, 100, 3500, 1830
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f3d9ce'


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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def lines(y, items, size, lh, c, sep):
        """items in full lines; no item is broken over two lines"""
        f, cur = font(size, 480), ''
        for i, s in enumerate(items):
            s += sep if i < len(items)-1 else ''
            if cur and d.textlength(cur+' '+s, font=f) > RR-L:
                d.text((L, y), cur, fill=c, font=f, anchor='ls')
                y, cur = y+lh, ''
            cur = (cur+' '+s).strip()
        d.text((L, y), cur, fill=c, font=f, anchor='ls')
        return y

    def name(x, y, s, hot, size=74):
        f = font(size, 700 if hot else 480, True)
        need(x+d.textlength(s, font=f) <= (X2-40 if x < X2 else RR), 'too wide: '+s)
        if hot:
            d.rectangle((x-10, y-size*.9, x+d.textlength(s, font=f)+10, y+size*.3), fill=MARK)
        d.text((x, y), s, fill=RUST if hot else INK, font=f, anchor='ls')

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    N, M = table('politics_shelf_43_names'), table('political_media_names')
    C = {r['words']: r for r in table('words_counted_in_the_whole_list')}
    whole = C['all names in the file']
    total, shelf = int(whole['names that have them, whole file']), len(N)
    grid = {}
    for r in N:
        if r['side in the picture']:
            grid.setdefault(int(r['row in the picture (our pairing)']), {})[r['side in the picture']] = r['name on the shelf']
    need(shelf == 43 and sorted(grid) == list(range(1, 10)) and sum('left' not in g for g in grid.values()) == 2, 'the shelf')

    t(L, 205, 'An ad list on a Microsoft website', 214, 600, serif=True, width=RR-L)
    t(L, 425, 'had “Right Wing Radicals”', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'Audiences that advertisers could pick. The list is from May 2021. Reporters asked in 2023, and Microsoft took it down.', 60, 450, SEC, width=RR-L)
    rule(588)
    t(L, 682, '1  Two lines of the list. Both are from an ad company called Dstillery', 68, 780, width=RR-L)
    y = 722
    with Image.open(ROOT/'build/crops/occupy.png') as z:
        k = (RR-L-60)/z.width
    for n in ('radicals', 'occupy'):
        with Image.open(ROOT/'build/crops'/(n+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+36
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (L+30, y+18))
        y += h+22
    y += 190
    for x, big, a, b in ((L, f'{total:,}', 'audiences on the list,', 'from 93 companies'), (X2, str(shelf), 'of them on Dstillery’s shelf', 'for politics')):
        z = t(x, y, big, 190, 650, serif=True)
        t(x+z+36, y-66, a, 58, 550, SEC)
        t(x+z+36, y+4, b, 58, 550, SEC)
    y += 74
    rule(y)
    y += 104
    t(L, y, '2  Seven pairs, left and right. And two names on the right without a twin', 78, 780, width=RR-L)
    y += 82
    t(L, y, 'Left', 56, 700, SEC)
    t(X2, y, 'Right', 56, 700, SEC)
    y += 20
    for i, g in sorted(grid.items()):
        d.line((L, y, RR, y), fill=RULE, width=3)
        y += 88
        if 'left' in g:
            name(L, y, g['left'], False)
        else:
            z = t(L, y-4, 'no such name', 60, 500, MUTE)
            for x in range(round(L+z+36), X2-120, 34):
                d.line((x, y-22, x+17, y-22), fill='#b5ae9f', width=4)
        name(X2, y, g['right'], 'left' not in g)
        y += 28
    d.line((L, y, RR, y), fill=RULE, width=3)
    rest = [r['name on the shelf'] for r in N if not r['side in the picture']]
    y += 66
    t(L, y, f'The other {len(rest)} names on that shelf', 54, 700, SEC)
    y = lines(y+62, rest, 50, 66, SEC, ',')+50
    rule(y)
    y += 96
    t(L, y, '3  What people read. Only the right has “Conspiracy Theories”', 78, 780, width=RR-L)
    y += 14
    side = {s: [r['name on the media shelf'] for r in M if r['side (our reading)'] == s] for s in ('left', 'right')}
    for i in range(max(map(len, side.values()))):
        y += 90
        for x, s in ((L, 'left'), (X2, 'right')):
            if i < len(side[s]):
                name(x, y, side[s][i], 'Conspiracy' in side[s][i] or 'Pro-life' in side[s][i], 70)
    y += 52
    rule(y)
    n = {k: int(C[k]['names that have them, whole file']) for k in ('radical left', 'conservative', 'liberal')}
    need(n['radical left'] == 2, 'radical left')
    for s, c in (('Against it: two keyword lists of other companies have “RadicalLeft” in the name. And Dstillery had fake news readers on both sides, left and right.', SEC),
                 ('Names on the left can lack a twin, too: “Feminism”, for example. Which name is left, right or a pair is our reading.', SEC),
                 (f'In the whole list both sides are named about alike: “conservative” in {n["conservative"]} names, “liberal” in {n["liberal"]}. The list doesn’t say who was put on an audience, or why.', SEC),
                 ('Some names on the list are keyword lists, not lists of people. Microsoft didn’t own the ad marketplace, Xandr, in May 2021. AT&T did.', SEC),
                 ('Sources: Xandr’s file of May 2021, saved by The Markup, every name searched on Dec. 30, 2026. The Markup, June 8, 2023.', MUTE),
                 ('The 43 names are counted without two add-ons, “Extreme Confidence” and “Extended Scale”.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
