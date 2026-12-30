"""Draws CARD.png and three previews: a passage cut out of the study and what gun owners said after the respect message."""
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

    Q, R, C = [table(n) for n in ('quotations', 'after_the_respect_message', 'counted')]
    words = [r['exact words'] for r in Q]
    n = {r['what']: int(r['number']) for r in C}
    award = [w for w in words if w.startswith('$')][0]
    bars = [r for r in R if not r['on the card'].startswith('All')]
    need(len(bars) == n['activities raised by the respect message'] == 8 and n['messages'] == 13, 'the bars')

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS)
        im.paste(z, (x, y))
        d.rectangle((x-3, y-3, x+z.width+2, y+z.height+2), outline='#bdb6a6', width=3)
        return y+z.height

    t(L, 226, 'They tested 13 messages on gun owners.', 240, 600, serif=True, width=RR-L)
    t(L, 460, 'Respect won.', 240, 600, RUST, serif=True)
    t(L, 586, 'The question was what gets a gun owner to speak up for gun laws.', 74, 450, SEC, width=RR-L)
    d.line((L, 640, RR, 640), fill=INK, width=4)

    t(L, 752, '1  The study’s advice on how to talk to you', 84, 780)
    low = crop('policy.png', L+3, 806, 2330)
    x = 2530
    t(x, 990, award, 220, 700, RUST, serif=True, width=RR-x)
    for i, s in enumerate(('awarded for the project by the', 'Robert Wood Johnson Foundation')):
        t(x, 1086+i*84, s, 64, 550, SEC, width=RR-x)
    t(x, 1430, f"{n['gun owners in the test']:,}", 220, 700, INK, serif=True)
    for i, s in enumerate(('gun owners in the test,', f"{n['Republicans among them']} of them Republicans", f"and {n['Democrats among them']} Democrats")):
        t(x, 1526+i*84, s, 64, 550, SEC, width=RR-x)
    y = max(low, 1700)+56
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+112, '2  After the respect message, they were more willing to do eight things', 84, 780, width=RR-L)
    top = y+160
    y = crop('best.png', L+3, top, 2330)-100
    for i, s in enumerate(('The study’s verdict', 'on its own messages')):
        t(x, top+(y+100-top)/2+8+i*88, s, 72, 650, SEC, width=RR-x)
    t(L, y+206, 'How much the answer rose, compared with gun owners who read statistics instead', 62, 450, SEC, width=RR-L)
    y += 262
    x0, full = 1560, 1660
    top = max(float(r['respect message']) for r in bars)
    for r in bars:
        v = float(r['respect message'])
        t(L, y+76, r['on the card'], 76, 600, width=x0-L-40)
        d.rectangle((x0, y+10, x0+full*v/top, y+94), fill=RUST)
        t(x0+full*v/top+28, y+78, r['respect message'], 76, 700)
        y += 116
    t(L, y+76, 'Give money', 76, 600, width=x0-L-40)
    d.rectangle((x0, y+10, x0+8, y+94), fill=MUTE)
    t(x0+38, y+76, 'The one thing that did not rise', 76, 600, SEC)
    y += 152
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The authors want fewer gun deaths. They say that most gun owners support such laws already.', 550, SEC),
                       ('Willing is not the same as doing. The study asked people what they would do.', 550, SEC),
                       ('Sources: Injury Epidemiology, Oct. 3, 2022, Tables 1 and 5 (both passages are cut out of the page, the marks are ours); Evidence for Action, project page.', 450, MUTE)):
        y += 84
        t(L, y, s, 64, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
