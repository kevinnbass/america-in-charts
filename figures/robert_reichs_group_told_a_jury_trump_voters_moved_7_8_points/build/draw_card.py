"""Draws CARD.png and three previews: the sentence on the Trump voters as the award entry prints it, four results, the purple places, the gifts of MoveOn by tax year."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#a9a294', '#f6df8e'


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

    S, G = {r['who moved']: r for r in table('scores')}, table('gifts')

    def crop(name, x, y, x2, k):
        """a cut-out in a thin frame from x to x2"""
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        need(z.width+50 <= x2-x, 'crop too wide: '+name)
        d.rectangle((x, y, x2, y+z.height+44), fill='#ffffff', outline='#bdb6a6', width=3)
        im.paste(z, (x+26, y+22))
        return y+z.height+44

    s1, s2 = 'Robert Reich’s group told a jury:', '“Trump voters moved 7.8 points”'
    size = 238
    while max(d.textlength(s, font=font(size, 600, True)) for s in (s1, s2)) > RR-L:
        size -= 1
    t(L, 215, s1, size, 600, serif=True)
    t(L, 215+size*1.03, s2, size, 600, RUST, serif=True)
    y = round(215+size*1.03+118)
    t(L, y, 'They moved towards more immigration after one video. The group entered it for a prize, the Shorty Impact Awards of 2024.', 62, 450, SEC, width=RR-L)
    y += 46
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '1  What the jury was told, cut out of the award entry', 66, 780)
    y += 130
    low = crop('voters', L, y, 2640, .95)
    x = 2720
    t(x, y+225, S['Current Trump voters']['points'], 330, 640, RUST, serif=True)
    t(x, y+320, 'points, by the group’s count', 56, 500, SEC, width=RR-x)
    t(x, y+392, 'The yellow is ours.', 56, 500, SEC)
    y = max(low, y+410)+44
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+94, '2  Two videos moved answers by 7.8 to 19.2 points, by the groups’ own count', 66, 780, width=RR-L)
    x0, k = 1690, 80
    y += 190
    for head, rows in (('Video on immigration, entered by Inequality Media', (('Current Trump voters', 'Immigration should be increased', 1), ('Viewers of 55 and older', 'Immigrants help the economy', 0))),
                       ('Video on prices, entered by its sister group, Inequality Media Civic Action', (('Right-leaning viewers in Pennsylvania', 'Companies are to blame for higher prices', 1), ('"Biden defectors" in Wisconsin', 'Companies are to blame for higher prices', 0)))):
        t(L, y, head, 56, 650, MUTE)
        y += 26
        y0 = y
        for who, what, right in rows:
            r = S[who]
            need(r['towards what'] == what, who)
            d.line((L, y, RR, y), fill=RULE, width=3)
            col = RUST if right else INK
            t(L, y+68, who.replace('"', '“', 1).replace('"', '”'), 62, 740, col, width=x0-L-40)
            t(L, y+130, what, 54, 500, SEC, width=x0-L-40)
            e = x0+float(r['points'])*k
            d.rectangle((x0, y+34, e, y+122), fill=RUST if right else PALE)
            t(e+24, y+116, r['points'], 108, 640, col, serif=True)
            y += 156
        if head.startswith('Video on prices'):
            five = x0+float(S['-']['points'])*k
            d.line((five, y0+12, five, y+66), fill=INK, width=6)
            t(five+22, y+64, '5 points are “considered a success”, says this entry', 54, 600)
            t(L, y+64, 'Rust: viewers on the right', 54, 600, RUST)
            y += 112
        else:
            y += 78
    d.line((L, y, RR, y), fill=INK, width=4)

    top, x2 = y, 2350
    t(L, top+94, '3  The aim: “inoculate” people, “purple” places included', 66, 780, width=2130)
    low = crop('purple', L, top+130, 2230, .608)
    t(L, low+76, 'From the entry on the immigration video. The yellow is ours.', 54, 500, SEC)
    mo = [r for r in G if r['giver'].startswith('MoveOn')]
    total = sum(int(r['dollars']) for r in mo)
    t(x2, top+94, '4  MoveOn gave the two groups', 66, 780, width=RR-x2)
    t(x2, top+250, f'${total:,}', 140, 640, serif=True)
    years = sorted({r['tax year'] for r in mo})
    need(years == [str(n) for n in range(2017, 2026)], 'the years')
    base, step = top+606, (RR-x2)/len(years)
    for i, n in enumerate(years):
        v = sum(int(r['dollars']) for r in mo if r['tax year'] == n)
        xx = x2+i*step
        d.rectangle((xx+8, base-v/540000*215, xx+step-8, base), fill=PALE)
        t(xx+step/2, base-v/540000*215-14, str(v//1000), 44, 600, a='m')
        t(xx+step/2, base+50, '’'+n[2:], 46, 500, MUTE, a='m')
        need(v % 1000 == 0, 'thousands')
    t(x2, base+116, 'thousand dollars by tax year, 2017 to 2025', 50, 500, SEC, width=RR-x2)
    y = max(low+72, base+116)+44
    d.line((x2-60, top+40, x2-60, y-20), fill=RULE, width=3)
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The video was public, and the entry says that it persuades “with facts alone”. The results are the groups’ own: the entries give', SEC),
                 ('no number of people tested. They tell how answers moved, not votes. The Trump voters and the Pennsylvanians saw different videos.', SEC),
                 ('MoveOn’s tax returns name general support and media production as the purpose. They don’t name either video or a test.', SEC),
                 ('Sources: entries of Inequality Media and Inequality Media Civic Action, 9th Shorty Impact Awards, 2024; tax returns of MoveOn.org Civic Action.', MUTE)):
        y += 74
        t(L, y, s, 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
