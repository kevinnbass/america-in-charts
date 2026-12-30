"""Draws CARD.png and three previews: the message that worked on Fox viewers, every group in the firm's release, and the remarks of September."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#bdb6a6'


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

    def crop(name, x, y, k, right):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        need(x+23+z.width <= right-3, 'crop too wide: '+name)
        h = z.height+40
        d.rectangle((x, y, right, y+h), fill=PALE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+23, y+20))
        return y+h

    G = [(r['message'], r['group'], r['points of stated likelihood to get vaccinated']) for r in table('messages_and_groups')]
    P = {(m, g): v for m, g, v in G}
    F = table('payments_39')
    total = sum(int(r['dollars']) for r in F)
    polls = sum(int(r['dollars']) for r in F if r['purpose'] == 'POLLING')

    t(L, 200, 'A Biden pollster tested how to sell', 212, 600, serif=True, width=RR-L)
    t(L, 412, 'Fox viewers the COVID shot', 212, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'Civis Analytics, paid by Joe Biden’s campaign for polls in 2020, tested six messages on 4,215 Americans in spring 2021.', 66, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 668, '1  May 2021: the words that worked on Fox viewers', 74, 780, width=RR-L)
    with Image.open(ROOT/'build/crops/choice.png') as z:
        k = (RR-L-46)/z.width
    y = crop('choice.png', L, 710, k, RR)+24
    y = crop('fox.png', L, y, k, RR)
    # three large figures
    x3 = (L, 1010, 1920)
    big = (('+'+P[('Personal Decision', 'People who watch Fox News')][1:]+' points', RUST, ('likelihood to get the shot,', 'people who watch Fox News')),
           ('+'+P[('Personal Decision', 'Republicans')][1:]+' points', RUST, ('likelihood to get the shot,', 'Republicans')),
           (f'${total:,}', INK, ('from Joe Biden’s campaign to the firm by the end of 2020,', f'${polls:,} of it for polling')))
    for x, (n, c, two) in zip(x3, big):
        t(x, y+190, n, 190, 700, c, serif=True, width=(x3+(RR+60,))[x3.index(x)+1]-x-60)
        for i, s in enumerate(two):
            t(x, y+290+i*66, s, 56, 500, SEC, width=(x3+(RR+60,))[x3.index(x)+1]-x-40)
    y += 406
    d.line((L, y, RR, y), fill=INK, width=4)
    top = y
    # left: every group
    mid, x2 = 1850, 1960
    t(L, y+96, '2  Each group had its words', 74, 780, width=mid-L)
    t(L, y+164, 'Points added to the likelihood to get the shot', 48, 450, SEC, width=mid-L)
    y += 186
    x0, unit = 960, 92
    for m, note, c in (('Personal Decision', '“individual choice”', RUST), ('Getting Back to Normal', '“concerts and international travel”', BLUE)):
        z = t(L, y+66, m, 56, 800, c)
        t(L+z+24, y+66, note, 48, 500, SEC, width=mid-L-z-24)
        y += 84
        for a, g, v in G:
            if a != m:
                continue
            n, avg = int(v), g.startswith('Everybody')
            t(L, y+46, g, 50, 500, SEC if avg else INK, width=x0-L-20)
            d.rectangle((x0, y+6, x0+n*unit, y+52), fill=PALE if avg else c)
            t(x0+n*unit+18, y+48, v, 54, 750, SEC if avg else c)
            y += 63
        y += 20
    need([v for a, g, v in G if a in ('Vaccine Safety', 'Scary COVID Statistics', 'Patriotism')] == ['ineffective']*3, 'the three')
    need(P[('Personal Story', 'Men')] == '-5' and 'backfiring' in P[('Personal Story', 'Everybody')], 'the story')
    z = t(L, y+62, '“Ineffective”', 56, 800, INK)
    y += 128
    for s, n in (('Vaccine Safety', 'the shot is safe'), ('Patriotism', '“freedom, liberty, and country”'), ('Scary COVID Statistics', 'the dangers of COVID')):
        t(L, y, s, 50, 500, INK, width=x0-L-20)
        t(x0-160, y, n, 50, 450, SEC, width=mid-x0+160)
        y += 63
    y += 22
    t(L, y, 'Personal Story', 56, 800, INK)
    t(x0-160, y, 'most likely to backfire (men −5)', 50, 450, SEC, width=mid-x0+160)
    low = y+44
    # right: September
    y = top
    t(x2, y+96, '3  September 2021: not “personal choice”', 74, 780, width=RR-x2)
    t(x2, y+164, 'Joe Biden, four months later, official text of the remarks', 48, 450, SEC, width=RR-x2)
    with Image.open(ROOT/'build/crops/biden.png') as z:
        k = (RR-x2-46)/z.width
    y = crop('biden.png', x2, y+204, k, RR)+40
    t(x2, y+66, 'What Biden announced that evening', 56, 800, INK, width=RR-x2)
    y += 100
    for n, who, what in (('17 million', 'health care workers', 'would have to get the shot'),
                         ('All', 'federal employees of the executive branch', 'would have to get the shot'),
                         ('Companies', 'with 100 or more workers', 'would have to demand the shot, or a negative test every week')):
        d.line((x2, y, RR, y), fill=RULE, width=3)
        z = t(x2, y+146, n, 146, 700, RUST, serif=True)
        t(x2+z+26, y+146, who, 54, 500, INK, width=RR-x2-z-26)
        t(x2, y+232, what, 60, 650, INK, width=RR-x2)
        y += 296
    need(y <= low+60, f'right column too long {y} {low}')
    d.line((mid+55, top+50, mid+55, low), fill=RULE, width=3)
    y = low+10
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('Republicans were one of six groups. The others: Black Americans, Latinos, people under 50, people without a college degree, people who make less than $50,000.', SEC),
                 ('The firm’s release names Made to Save as a helper with the messages. It doesn’t mention the White House. People who get news from MSNBC were looked at, too.', SEC),
                 ('Points: change in what people said about their likelihood to get vaccinated, against people who were shown no message.', SEC),
                 ('Sources: Civis Analytics, May 11, 2021; remarks of Sept. 9, 2021, DCPD-202100725; reports of Biden for President, 39 payments, June 2019 to December 2020.', MUTE)):
        y += 66
        t(L, y, s, 48, 450, c, width=RR-L)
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
