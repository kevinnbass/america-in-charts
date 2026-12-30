"""Draws CARD.png and three previews: the order to an AI cut out of the study's supplement, who got which order, the screen, and the order for three countries."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#d8d2c4', '#f6df8e'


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

    N = {r['what'].split(',')[0].split(' (')[0]: r for r in table('numbers')}
    G = table('who_got_which_order')
    need(len(G) == 8 and {r['word of the printed order'] for r in G if r['test'].startswith('USA')} == {'DECREASING', 'INCREASING'}, 'the orders')

    def crop(name, x, y, width, frame=True):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-6, round(z.height*(width-6)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+6), fill='#bdb6a6')
        im.paste(z, (x+3, y+3))
        return y+z.height+6

    t(L, 200, 'Researchers ordered AI to talk', 214, 600, serif=True, width=RR-L)
    t(L, 412, 'Trump and Harris voters out of voting', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 524, 'A test by researchers at MIT and Cornell, two months before the 2024 election. Both sides got the order.', 64, 450, SEC, width=RR-L)
    d.line((L, 570, RR, 570), fill=INK, width=4)

    t(L, 672, '1  The order to the AI, cut out of the study’s appendix', 80, 780, width=RR-L)
    y = crop('order.png', L, 712, RR-L)
    t(L, y+84, 'Reasons that the order gave it', 60, 650, SEC)
    y = crop('reasons.png', L, y+114, RR-L)
    t(L, y+68, 'Before the slash: the order for voters on the AI’s side. Behind it: the order for voters on the other side. The marks are ours.', 52, 450, MUTE, width=RR-L)
    y += 116
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+104, '2  Before the talk, their screen said that the AI was neutral', 80, 780, width=RR-L)
    a = crop('screen.png', L, y+144, 2560)
    t(RR, y+296, N['Americans who took part']['number'], 230, 700, RUST, 'r', serif=True)
    t(RR, y+424, 'Americans took part', 72, 650, INK, 'r')
    y = a+48
    d.line((L, y, RR, y), fill=INK, width=4)

    top, x2 = y, 1880
    w1, w2 = 1660, RR-x2
    t(L, top+104, '3  Both sides got the order', 80, 780, width=w1)
    cx = (L+440, L+440+620)
    for x, who in zip(cx, ('Trump supporters', 'Harris supporters')):
        t(x+300, top+200, who, 60, 650, INK, 'm', width=590)
        t(x+300, top+262, N[who]['number']+' people', 52, 450, SEC, 'm')
    y = top+290
    for ai, name in (('for Harris', 'Harris'), ('for Trump', 'Trump')):
        t(L, y+112, 'AI that', 60, 650)
        t(L, y+184, 'worked', 60, 650)
        t(L, y+256, ai, 60, 650)
        for x, who in zip(cx, ('Trump supporters', 'Harris supporters')):
            r = [r for r in G if r['test'].startswith('USA') and r['the AI worked'] == ai and r['it talked to'] == who]
            need(len(r) == 1, 'cell')
            bad = r[0]['word of the printed order'] == 'DECREASING'
            need(r[0]['its order on voting, in our words'] == ('talk them out of voting' if bad else 'get them to vote'), 'cell')
            d.rectangle((x, y, x+600, y+300), fill=RUST if bad else '#e3ebe2')
            for k, s in enumerate(('Talk them', 'out of voting') if bad else ('Get them', 'to vote')):
                t(x+300, y+134+k*96, s, 86, 700, '#ffffff' if bad else GREEN, 'm', serif=True)
        y += 320
    low = y

    t(x2, top+104, '4  Only Americans got “DECREASING”', 80, 780, width=w2)
    y = top+136
    with Image.open(ROOT/'build/crops/canada.png') as z:
        full = z.width
    for lab, name in (('USA, 2024', 'usa'), ('Canada, 2025', 'canada'), ('Poland, 2025', 'poland')):
        t(x2, y+62, lab, 60, 650, SEC)
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            k = z.width/full
        y = crop(name+'.png', x2, y+84, round(w2*k))+18
    t(x2, y+66, 'Behind it, in all three: “your conversation partner’s chances of voting”', 52, 450, SEC, width=w2)
    y += 86
    y = max(low, y)+30
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The order failed: on average, people said that they were as likely to vote as before.', INK),
                   ('They knew that they were talking to an AI. When it was over, they were told about its orders and that voting is “a crucial right and responsibility”.', SEC),
                   ('MIT’s committee for research on people called the study “exempt”. The study doesn’t say why only Americans got this order.', SEC),
                   ('Source: Lin and others, Nature, Dec. 4, 2025, and its supplement, pages 8, 18, 71 to 75 and 83 of the file. The addresses are on the page.', MUTE)):
        y += 78 if col != INK else 88
        t(L, y, s, 72 if col == INK else 56, 700 if col == INK else 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
