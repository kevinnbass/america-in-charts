"""Draws CARD.png and three previews: the report's words cut out of the record, the sum awarded, and the four wordings with the words on whom they worked best."""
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

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        long = d.textlength(s, font=font(size, w, serif))
        need((x+long if a == 'l' else x) <= RR+4 and (x if a == 'l' else x-long) >= L, 'over the edge: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return long

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.31), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-46, round(z.height*(width-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+20))
        return y+h

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    F, C = table('the_four_wordings'), {r['what']: r['number'] for r in table('what_was_counted')}
    a, b = C['First day of the award'][:4], C['Last day of the award'][:4]
    t(L, 206, 'Say floods, not degrees.', 220, 600, serif=True)
    t(L, 426, 'It worked better on Republicans.', 220, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'From the report on a National Science Foundation award that tested how to talk about climate change', 62, 450, SEC, width=RR-L)
    d.line((L, 588, RR, 588), fill=INK, width=4)
    t(L, 682, '1  The report’s own words, cut out of the government’s record', 66, 780)
    y = crop('floods.png', L, 720, RR-L)+34
    cw = 2200
    y2 = crop('skeptics.png', L, y, cw)
    x, w = L+cw+80, RR-L-cw-80
    t(x, y+62, 'Awarded for this research', 62, 600, SEC)
    t(x, y+284, '$'+C['Dollars awarded'], 240, 700, RUST, serif=True, width=w)
    t(x, y+384, f'to the University of Washington, {a} to {b}', 54, 480, SEC, width=w)
    y = max(y2, y+390)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '2  Four things that worked, and on whom they worked best', 66, 780)
    x1, x2, x3 = L+130, 1540, 2550
    y += 180
    for x, s in ((x1, 'What to say'), (x2, 'What it did'), (x3, 'On whom most')):
        t(x, y, s, 50, 600, MUTE)
    y += 30
    for r in F:
        need(r['words of the report on whom'] in Q[r['quotation']], 'on whom: '+r['number'])
        d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+104, r['number'], 100, 700, RUST, serif=True)
        ends = [para(x1, y+100, r['wording'], 84, x2-x1-60, 650, lh=1.12),
                para(x2, y+92, r['what it did'], 66, x3-x2-80, 480, SEC, 1.24, False),
                para(x3, y+98, '“'+r['words of the report on whom']+'”', 84, RR-x3, 600, lh=1.16, mark='“'+r['words of the report on whom']+'”')]
        y = max(ends)-14
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The wordings were tested on people across the political spectrum, not made against conservatives. A range is more honest than one number.', SEC),
                 ('The report has no list of four. The order is ours. It prints no sizes for these effects by party, so none are drawn.', SEC),
                 ('Source: National Science Foundation, award 1430781, with the report of Nov. 28, 2018, read on Dec. 30, 2026. The marks are ours.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, c, width=RR-L)
    y = int(y+56)
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, y))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
