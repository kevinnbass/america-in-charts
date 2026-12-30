"""Draws CARD.png and the previews: the line of an Amazon e-mail that lists three "do not promote" classes, what a book loses in such a class, and four dates."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#6d695f', '#d9d3c5', '#b23a14'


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

    def para(x, y, s, size, width, w=480, c=INK, lh=1.24, serif=True):
        line, f = '', font(size, w, serif)
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                line, y = z, y+size*lh
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y

    def crop(name, scale, marks=()):
        """a cut of the page, enlarged; marks are yellow bands in pixels of the cut"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        z = z.resize((round(z.width*scale), round(z.height*scale)), Image.Resampling.LANCZOS)
        band = Image.new('RGB', z.size, 'white')
        for a, b in marks:
            ImageDraw.Draw(band).rectangle((a*scale, 0, b*scale, z.height), fill='#f9dc74')
        return ImageChops.multiply(z, band)

    def frame(y, h):
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='white')

    LOSE, CAL, N = table('what_a_book_loses'), table('calendar'), {r['what']: r['number'] for r in table('counted')}
    need(len(LOSE) == int(N['Things that a vaccine book loses']) and len(CAL) == 4, 'tables')
    t(L, 214, 'Amazon had a “do not promote” class', 210, 600, serif=True, width=RR-L)
    t(L, 436, 'called “Transgender Youth”', 210, 600, RUST, serif=True, width=RR-L)
    t(L, 552, 'An e-mail inside Amazon, March 8, 2021. A committee in Congress printed it in 2024.', 64, 450, SEC, width=RR-L)
    d.line((L, 606, RR, 606), fill=INK, width=4)
    t(L, 712, '1  An employee lists the classes', 76, 780)
    head = crop('header.png', 2.9)
    one, two = crop('classes_1.png', 8.4, ((88, 306),)), crop('classes_2.png', 8.4, ((0, 389),))
    y = 762
    h = head.height+one.height+two.height+136
    frame(y, h)
    im.paste(head, (L+44, y+34))
    im.paste(one, (L+46, y+34+head.height+44))
    im.paste(two, (L+46, y+34+head.height+44+one.height+20))
    y += h
    t(L, y+82, 'One line of the page, cut in two. DNP is short for Do Not Promote: Amazon can still sell the book, but stops recommending it.', 64, 550, SEC, width=RR-L)
    y += 144
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+106, '2  What a book loses in such a class', 76, 780)
    t(L, y+190, 'From Amazon’s notes on books against vaccines, for a meeting with Biden’s White House', 58, 450, SEC, width=RR-L)
    y += 292
    cw = (RR-L)/3
    for i, r in enumerate(LOSE):
        x, yy = L+cw*(i % 3), y+(i//3)*108
        d.line((x, yy-23, x+38, yy-23), fill=RUST, width=9)
        t(x+62, yy, r['item in plain words'], 60, 620, width=cw-90)
    y += 2*108+62
    s = crop('store.png', (RR-L-90)/1968, ((8, 1960),))
    frame(y, s.height+70)
    im.paste(s, (L+45, y+35))
    y += s.height+70
    t(L, y+78, 'The same notes, on what it means to take a book out of these tools', 58, 450, SEC, width=RR-L)
    y += 140
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+106, '3  Now look at the calendar', 76, 780)
    y += 196
    cw = (RR-L)/4
    d.line((L, y, RR, y), fill=MUTE, width=6)
    low = y
    for i, r in enumerate(CAL):
        x, hot = L+cw*i, i == 2
        d.ellipse((x, y-24, x+48, y+24), fill=RUST if hot else INK)
        t(x, y+110, r['when'], 72, 780, RUST if hot else INK, width=cw-60)
        low = max(low, para(x, y+200, r['what'], 66, cw-70, 500))
    y = low+76
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, c in (('The e-mail doesn’t say which books were in the class, neither these two nor any others. They could have come from any side.', 620, INK),
                     ('The list in part 2 is about vaccine books. Amazon told the senators openly that it doesn’t sell books “that frame LGBTQ+ identity as a mental illness”.', 450, SEC),
                     ('Sources: House Judiciary Committee, May 1, 2024, printed pages 860, 873, 874; Jordan and Buck to Bezos, March 11, 2021; National Catholic Register; Fox Business.', 450, MUTE)):
        y += 72
        t(L, y, s, 54, wt, c, width=RR-L)
    y += 56
    need(y <= H, 'too tall: '+str(y))
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
