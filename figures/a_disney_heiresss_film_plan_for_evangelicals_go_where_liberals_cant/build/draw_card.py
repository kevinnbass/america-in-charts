"""Draws CARD.png and three previews: three passages cut out of a film campaign's report, its size, its stars for members of Congress, its two audiences."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#d8d2c4', '#b23a14'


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
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.24, serif=True):
        f, line = font(size, w, serif), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, ''
            line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y

    def crop(name, x, y):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        w, h = z.width+46, z.height+40
        d.rectangle((x, y, x+w, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+23, y+20))
        return y+h

    said = {(r['what'], r['page']): r['exact words'] for r in table('quotations')}
    need('12 states and 58 congressional districts' in said['the size', '11'] and '8,400 pastors' in said["the pastors' list", '19'], 'the size')
    stars = table('stars')
    need(len(stars) == 6, 'six stars')

    t(L, 192, 'A Disney heiress’s film plan for evangelicals:', 170, 600, serif=True, width=RR-L)
    t(L, 412, '“Go Where Liberals Can’t”', 236, 600, RUST, serif=True, width=RR-L)
    t(L, 520, 'From the 72-page report on the campaign behind Abigail Disney’s film “The Armor of Light”, 2015 to 2016.', 60, 450, SEC, width=RR-L)
    d.line((L, 562, RR, 562), fill=INK, width=4)
    t(L, 650, '1  The goal, cut out of page 4', 66, 780)
    y = crop('goal', L, 684)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+88, '2  Page 7: “Branding with a Second Christian Identity”', 72, 780, width=2120)
    x2, w2 = 2270, RR-2270
    t(x2, y+88, 'How big it was', 66, 780)
    top = y+122
    low = crop('where_how', L, top)
    y = top+160
    for n, s in (('12', 'states'), ('58', 'congressional districts'), ('8,400', 'pastors on a bought email list')):
        z = t(x2, y, n, 204, 700, RUST, serif=True)
        t(x2+z+30, y, s, 58, 560, width=w2-z-30)
        y += 204
    y -= 100
    d.line((x2, y, RR, y), fill=INK, width=4)
    t(x2, y+84, 'What it wanted, page 8', 66, 780)
    y = crop('wanted', x2, y+118)+56
    d.line((x2, y, RR, y), fill=INK, width=4)
    t(x2, y+84, 'Members of Congress got stars', 66, 780, width=w2)
    t(x2, y+158, 'One for each of these, page 11', 52, 500, SEC)
    y += 256
    for r in stars:
        d.text((x2, y), '★', fill=RUST, font=font(62, 700), anchor='ls')
        t(x2+78, y, r['on the card'], 62, 520, width=w2-78)
        y += 94
    need(y-94 <= low, 'the right column is too long: %d %d' % (y-94, low))
    y = low+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+88, '3  One film, two audiences', 66, 780)
    y += 178
    b2 = 1840
    a = para(L, y+82, 'An online channel called Sword of the Spirit, with a Bible devotional every week. “The audience was exclusively evangelical, conservative Christian.” The report says why it had a name of its own: “because the filmmaker was an outsider to the evangelical audience”.', 62, 1600)
    b = para(b2, y+82, 'Screenings “by request only”, mostly not advertised, “to avoid alienating evangelical groups”.', 62, 1640)
    t(L, y, 'For evangelicals', 62, 780, RUST)
    t(b2, y, 'For gun control and progressive religious groups', 62, 780, RUST, width=1660)
    y = max(a, b)+52
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The film was no secret, and its pastor was a real evangelical minister who opened the second channel himself. Pastors were invited to watch the whole film.', SEC),
                   ('The report says: “our goals weren’t explicitly political”. The Christian brand is one of seven tools on page 7, under the heading “HOW”.', SEC),
                   ('Source: Peace is Loud, “The Armor of Light Impact Report”, August 2017, pages 4, 7, 8, 9, 11, 12, 13, 19 and 57. The marks are ours.', MUTE)):
        y += 66
        t(L, y, s, 48, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
