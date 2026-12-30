"""Draws CARD.png and three previews: the slide that names Republicans, the count of both parties, the reason, the orders to the police and the complaint."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14'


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

    def crop(name, x1, y, x2, pad=20):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        w = x2-x1-6-2*pad
        z = z.resize((w, round(z.height*w/z.width)), Image.Resampling.LANCZOS)
        h = z.height+2*pad+6
        d.rectangle((x1, y, x2, y+h), fill='#bdb6a6')
        d.rectangle((x1+3, y+3, x2-3, y+h-3), fill='#ffffff')
        im.paste(z, (x1+3+pad, y+3+pad))
        return y+h

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    n = {r['word'].split(',')[0]: r for r in table('words_in_the_189_slides')}
    F = {r['what']: r['number'] for r in table('figures')}
    rep, dem, slides = n['Republican']['times'], n['Democrat']['times'], F['slides in the six decks']
    need(rep == '1' and dem == '0' and sum(int(r['slides']) for r in table('six_slide_decks')) == int(slides), 'the count')

    t(L, 200, 'Police course on extremists names', 206, 600, serif=True, width=RR-L)
    t(L, 412, '“some Republican politicians”', 206, 600, RUST, serif=True)
    t(L, 526, f'Homeland Security awarded {F["awarded by Homeland Security"]} for the course in September 2022. By September 2024, {F["people who took the course"]} people had taken it.', 58, 450, SEC, width=RR-L)
    rule(572)
    t(L, 664, '1  Slide 13 of the lesson “How Extremists Enter Communities”', 66, 780, width=RR-L)
    y = crop('slide13', L, 700, RR, 0)

    y += 40
    z = t(L, y+232, rep, 300, 700, RUST, serif=True)
    t(L+z+40, y+130, 'time Republicans are named', 72, 780)
    t(L+z+40, y+216, f'by party, in all {slides} slides of the course', 60, 480, SEC)
    x = 1840
    z = t(x, y+232, dem, 300, 700, INK, serif=True)
    t(x+z+40, y+130, 'times Democrats are named', 72, 780)
    t(x+z+40, y+216, f'by party, in all {slides} slides of the course', 60, 480, SEC)
    y += 270
    rule(y)

    t(L, y+90, '2  Why that is in a lesson on extremists', 66, 780)
    y += 126
    a = crop('values', L, y, 1770)
    b = crop('violation', 1830, y, RR)
    t(1830, b+84, 'Slide 12, one slide earlier.', 56, 650, SEC)
    t(1830, b+160, 'Marriage is the first example of a “sacred value”.', 56, 480, SEC, width=RR-1830)
    t(1830, b+236, 'Abortion is on the list from both sides.', 56, 480, SEC, width=RR-1830)
    y = max(a, b+260)+30
    rule(y)

    t(L, y+90, '3  What the police are told to do', 66, 780)
    y = crop('hatemap', L, y+126, RR, 0)+18
    y = crop('gunshops', L, y, RR, 0)
    t(L, y+66, '“SPL” is the Southern Poverty Law Center. Its map has had Alliance Defending Freedom, a group of Christian lawyers, on it since 2016.', 54, 480, SEC, width=RR-L)
    y += 100
    rule(y)

    t(L, y+90, '4  Some in the first classes complained', 66, 780)
    y = crop('complaint', L, y+126, RR, 16)+34
    rule(y)
    for s, col in (('Against a big reading: the slide says what politicians said. It doesn’t call Republicans extremists. The course covers the left, too, and Antifa has its own slides.', SEC),
                   ('The group says that it then covered left and right. President Biden, a Democrat, is named as the target of a plot. No document shows that every class saw slide 13.', SEC),
                   ('Sources: the six slide decks and the final report of the International Center for the Study of Violent Extremism; USAspending; testimony of Alliance Defending Freedom. Marks are ours.', MUTE)):
        y += 66
        t(L, y, s, 48, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    need(p.height <= 1.2*W, f'too tall: {p.height}')
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
