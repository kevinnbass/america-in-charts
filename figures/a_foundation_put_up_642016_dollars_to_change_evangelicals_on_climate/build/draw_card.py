"""Draws CARD.png and three previews out of tables/ and build/crops."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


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
    G, C, A = table('the_three_grants'), table('the_eight_campus_grants'), table('all_49_grants')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None, right=False):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='rs' if right else 'ls')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, width, pad=26):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-2*pad)/z.width
            z = z.resize((width-2*pad, round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, x+width, y+h), fill=z.getpixel((2, 2)), outline='#a79f93', width=3)
        im.paste(z, (x+pad, y+pad))
        return y+h

    total = sum(int(r['approved'].replace('$', '').replace(',', '')) for r in G)
    t(L, 206, f'A foundation put up ${total:,}', 236, 600, serif=True, width=RR-L)
    t(L, 430, 'to change evangelicals on climate', 236, 600, RUST, serif=True, width=RR-L)
    t(L, 552, 'Three grants of the Arthur Vining Davis Foundations, named for the man who ran the aluminum giant Alcoa', 62, 450, SEC, width=RR-L)
    d.line((L, 598, RR, 598), fill=INK, width=4)
    t(L, 692, f"1  Why evangelicals? The page of the {G[0]['approved']} grant says it", 66, 780)
    y = crop('force.png', L, 734, RR-L, 44)
    t(L, y+72, '“They” is Westmont, the Christian college in California that got the grant.', 54, 480, SEC)
    y += 284
    for x, r in zip((L, 1370, 2380), G, strict=True):
        t(x, y, r['approved'], 190, 650, RUST, serif=True)
        t(x, y+94, f"{r['receiver']}, {r['day approved'][-4:]}", 58, 720)
        t(x, y+164, r['what for'], 56, 480, SEC)
    y += 214
    d.line((L, y, RR, y), fill=INK, width=4)
    w, x2 = 1660, 1840
    t(L, y+92, '2  The goal, in the planning grant', 66, 780)
    t(x2, y+92, '3  The podcast grant picks its listeners', 66, 780, width=w)
    a, b = crop('subculture.png', L, y+134, w), crop('minority.png', x2, y+134, w)
    y = max(a, b)+52
    d.line((L, y, RR, y), fill=INK, width=4)
    meat = [r for r in C if r['less meat or plant-based food'] == 'yes']
    need((len(C), len(meat)) == (8, 4), 'the campus grants')
    top = y
    t(L, y+92, '4  Eight Christian campuses got Westmont’s grants', 66, 780, width=w)
    t(L, y+164, 'Four of them for less meat or plant-based food', 54, 480, SEC, width=w)
    y += 186
    for r in C:
        hot = r in meat
        y += 78
        if hot:
            d.rectangle((L-14, y-58, L+w, y+18), fill=MARK)
        t(L, y, r['grant'], 52, 720, RUST)
        t(L+200, y, r['campus'].replace(' University', ''), 52, 640)
        t(L+w-16, y, r['on the card'], 50, 480, SEC if not hot else INK, right=True)
    left = y
    named = [r for r in A if int(r['evangelical'])]
    other = [r for r in A if any(int(r[k]) for k in ('liberal', 'progressive', 'Democrat'))]
    need((len(A), len(named), len(other)) == (49, 5, 0), 'the 49 grants')
    y = top
    t(x2, y+92, f'5  All {len(A)} grants in the foundation’s environment program', 66, 780, width=w)
    t(x2, y+164, 'One square is one grant and its description', 54, 480, SEC, width=w)
    s, g = 98, 20
    for i in range(len(A)):
        c, r = i % 14, i//14
        x, z = x2+c*(s+g), y+208+r*(s+g)
        d.rectangle((x, z, x+s, z+s), fill=RUST if i < len(named) else '#d9d3c5')
    y += 208+4*(s+g)+124
    n = t(x2, y, str(len(named)), 150, 650, RUST, serif=True)
    t(x2+n+36, y-8, 'name evangelicals', 60, 640)
    n = t(x2, y+140, str(len(other)), 150, 650, INK, serif=True)
    t(x2+n+36, y+132, 'name liberals, progressives or Democrats', 60, 640, width=w-n-36)
    y = max(left+18, y+140)+52
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The people doing this are Christians themselves, working with students “who care deeply about climate change”. Panels 1 to 3 are the grantees’ plans.', SEC),
                 ('A campaign for “politically moderate suburban women” got more. The sums are approved sums. Westmont paid part of its program.', SEC),
                 ('Sources: Arthur Vining Davis Foundations, grant pages and database, read Dec. 30, 2026; Westmont College, March 25, 2025, and Aug. 20, 2026.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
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
