"""Draws CARD.png and three previews: three passages cut out of an ad agency's entry for a prize, and the nine finalists of its category."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    F = table('nonprofit_finalists')
    need(len(Q) == 13 and len(F) == 9 and 'pro-bono' in Q['brand'], 'the tables')

    def crop(name, y):
        """a cut-out at its own size in a thin frame"""
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        need(L+30+z.width+20 <= RR, 'too wide: '+name)
        h = z.height+60
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+30, y+34))
        return y+h

    def line(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    t(L, 194, 'An ad agency invented a patriotic brand', 206, 600, serif=True, width=RR-L)
    t(L, 408, 'to get conservatives vaccinated', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 530, 'The brand was Delta Variant Force. The agency, Fitzco, describes it in its entry for the Shorty Awards, a prize for social media.', 60, 450, SEC, width=RR-L)
    line(576)
    t(L, 678, '1  The agency wanted a message for conservatives', 76, 780)
    y = crop('audience.png', 720)+40
    line(y)
    t(L, y+100, '2  So it made a patriotic brand and asked right-wing media for help', 76, 780)
    y = crop('brand.png', y+142)
    t(L, y+76, '“Bare arms” is the entry’s spelling: the right to bear arms, with the sleeve rolled up.', 60, 550, SEC, width=RR-L)
    y += 116
    line(y)
    t(L, y+100, '3  It didn’t work, the agency writes', 76, 780)
    y = crop('result.png', y+142)+40
    line(y)
    x2 = 1330
    t(L, y+100, '4  The agency’s pay', 76, 780, width=x2-L-60)
    t(x2, y+100, 'The entry was a finalist, one of nine in Non-Profit', 76, 780, width=RR-x2)
    t(L, y+316, '“pro-bono”', 210, 640, RUST, serif=True, width=x2-L-60)
    t(L, y+424, 'That means it worked for free.', 60, 550, SEC, width=x2-L-60)
    top = y+190
    for i, r in enumerate(F):
        x, yy = x2+(i//5)*1090, top+(i % 5)*76
        ours = r['entry'] == 'Delta Variant Force'
        t(x, yy, r['entry'].replace('"In an instant"', '“In an instant”').replace("'", '’').replace(' - ', ' – '), 54, 800 if ours else 500, RUST if ours else INK, width=1060)
    y += 540
    line(y)
    for s, wt, col in (('The agency worked for free, and the brand raised money for the CDC Foundation, a charity, to pay for COVID-19 staff, oxygen and shots.', 450, SEC),
                       ('The entry’s reason: Republicans were less likely to be vaccinated and more likely to die of the virus. Its line on the bots may be a joke.', 450, SEC),
                       ('Sources: the entry of Fitzco and the list of finalists, 14th Annual Shorty Awards. The passages are cut from the entry; the marks are ours.', 450, MUTE)):
        y += 76
        t(L, y, s, 56, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
