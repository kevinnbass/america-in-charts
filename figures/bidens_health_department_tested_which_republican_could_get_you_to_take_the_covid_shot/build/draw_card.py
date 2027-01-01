"""Draws CARD.png and three previews: the line of the form, the five arguments and the second test, cut out of the health department's documents."""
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

    def crop(name, x, y, width, pad=20):
        x, y = int(x), int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+z.height+2*pad-3), fill='white')
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    A, B, Q = table('the_five_arguments'), table('the_second_test'), table('quotations')
    need(len(A) == 5 and len(B) == 3, 'the tables')
    cost = [r['exact words'].split('$')[1] for r in Q if r['exact words'].startswith('Annual Cost')]
    need(len(cost) == 1, 'the cost')

    t(L, 196, 'Biden’s health department tested which', 206, 600, serif=True, width=RR-L)
    t(L, 398, 'Republican could get you vaccinated', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 512, 'The form of its weekly poll on COVID, July 2021. This question was only for people without the shot, or who wouldn’t say.', 60, 450, SEC, width=RR-L)
    d.line((L, 556, RR, 556), fill=INK, width=4)

    t(L, 646, '1  What the form calls it, and what it asked', 68, 780)
    y = crop('label.png', L, 678, RR-L, 26)
    y = crop('question.png', L, y+18, RR-L, 26)

    y += 46
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+90, '2  The five arguments, cut out of the form', 68, 780)
    top, w = y+118, 1106
    X = [L, L+w+41, RR-w]

    def arg(k, y, head, name):
        t(X[k], y+62, head, 54, 760, RUST, width=w)
        return crop(name, X[k], y+84, w)

    a = arg(0, top, 'The Republican senators', 'senators.png')
    a = arg(0, a+18, 'Mitch McConnell', 'mcconnell.png')
    b = arg(1, top, 'Donald Trump', 'trump.png')
    b = arg(1, b+18, 'Ten Republican doctors in Congress', 'doctors.png')
    c = arg(2, top, 'Trump’s Operation Warp Speed', 'warp_speed.png')
    z = t(X[0], a+400, '0', 480, 700, serif=True)
    for k, s in enumerate(('of the five', 'quotes', 'a Democrat')):
        t(X[0]+z+44, a+190+k*96, s, 84, 700)
    t(X[2], c+176, '$'+cost[0], 170, 700, serif=True, width=w)
    for k, s in enumerate(('in all, by the government’s estimate, for', 'its COVID polls, ad tests and focus groups')):
        t(X[2], c+244+k*60, s, 50, 550, SEC, width=w)
    y = max(b, a+420, c+330)+46

    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+90, '3  The second test was for everybody. The people were split by lot.', 68, 780, width=RR-L)
    y += 122
    x2 = 760
    for one, two, name in (('One third', 'read', 'six_weeks.png'), ('One third', 'read', 'no_problems.png')):
        t(L, y+90, one, 72, 760, RUST)
        t(L, y+164, two, 72, 760, RUST)
        y = crop(name, x2, y, RR-x2)+18
    t(L, y+72, 'One third', 72, 760, RUST)
    t(x2, y+72, 'read nothing. Then all were asked how much they believe in long-term side effects.', 66, 600, width=RR-x2)
    y += 118
    t(L, y+52, 'What the department wrote to the White House budget office about both tests', 54, 600, SEC)
    y = crop('budget.png', L, y+76, RR-L, 26)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('These Republicans had spoken up for the shot in public, and the form quotes them. Every campaign tests its messages.', INK),
                 ('Earlier in 2021 the same poll had asked if a word from President Biden or Vice President Harris would get people vaccinated.', INK),
                 ('Everybody without the shot was to get the five arguments, whatever their party. The filing has no results, and no document here is an ad with these lines.', SEC),
                 ('The red marks are ours. The page breaks inside the first argument, and it’s joined here. The form is a Word file, cut from our print of it.', SEC),
                 ('Sources: White House budget office, file 0990-0476, reginfo.gov, filing approved July 20, 2021. Every document with its address on the page.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+54)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
