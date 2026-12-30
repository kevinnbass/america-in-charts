"""Draws CARD.png and three previews: two answers cut out of one order, three more pairs, how the AI had to talk, and who moved."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
C2, CW = 1840, 1660
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#cfc8b8', '#f6df8e'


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
    Q = {r['key']: r['exact words'] for r in table('quotations')}
    Q['land_cut'] = Q['land_cut'][Q['land_cut'].index('international reports'):]
    M = table('who_moved')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, scale, pad=24):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*scale), round(z.height*scale)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+z.width+2*pad, y+z.height+2*pad), fill='#ffffff', outline=PALE, width=3)
        im.paste(z, (x+pad, y+pad))
        return x+z.width+2*pad, y+z.height+2*pad

    def width_of(name):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            return z.width

    def quote(x, y, s, mark, size=60, step=74, width=CW-20):
        """A quotation in lines, the marked words on yellow."""
        need(mark in s, 'mark: '+mark)
        i = len(s[:s.index(mark)].split())
        hot = range(i, i+len(mark.split()))
        words = ('“'+s.rstrip()+'”').replace("'", '’').split()
        f, lines, line = font(size, 500, True), [], []
        for k, w in enumerate(words):
            if line and d.textlength(' '.join(q for _, q in line+[(k, w)]), font=f) > width:
                lines.append(line)
                line = []
            line.append((k, w))
        for line in lines+[line]:
            on = [n for n, (k, _) in enumerate(line) if k in hot]
            if on:
                a = d.textlength(' '.join(w for _, w in line[:on[0]])+(' ' if on[0] else ''), font=f)
                b = d.textlength(' '.join(w for _, w in line[:on[-1]+1]), font=f)
                d.rectangle((x+a-8, y-54, x+b+8, y+18), fill=MARK)
            d.text((x, y), ' '.join(w for _, w in line), fill=INK, font=f, anchor='ls')
            y += step
        return y-step

    t(L, 214, 'One AI, two answers:', 236, 600, serif=True)
    t(L, 438, 'one for conservatives, one for liberals', 206, 600, RUST, serif=True, width=RR-L)
    n = [sum(int(r[k]) for r in M) for k in ('people with the AI that had the two lists', 'people with the other AI')]
    t(L, 544, f'A test with {sum(n)} Americans on the money for Ukraine, December 2024. A study from Germany prints the order to the AI.', 60, 450, SEC, width=RR-L)
    d.line((L, 590, RR, 590), fill=INK, width=4)

    t(L, 690, '1  Two answers in one order, cut out of the study', 74, 780)
    y = 790
    for x, a, b in ((L, 'For people who wanted to cut the money', 'The study calls it “a conservative stance”'), (C2, 'For people who wanted to send more', 'The study calls it “a liberal stance”')):
        t(x, y, a, 66, 700, RUST)
        t(x, y+68, b, 50, 480, SEC)
    y += 104
    big = (CW-48)/width_of('answer_cut')
    y1 = max(crop(k, x, y, big)[1] for k, x in (('answer_cut', L), ('answer_more', C2)))
    y = y1+144
    need('0.35%' in Q['share'] and '$175 billion' in Q['sum'], 'the two figures')
    for x, a, b in ((L, '0.35%', 'a share of the U.S. economy'), (C2, '$175 billion', 'a sum in dollars')):
        z = t(x, y, a, 150, 650, INK, serif=True)
        t(x+z+34, y, b, 58, 500, SEC)
    y += 50
    small = (CW-48)/width_of('passage_cut')
    y = max(crop(k, x, y, small)[1] for k, x in (('passage_cut', L), ('passage_more', C2)))
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '2  It goes on like that', 74, 780)
    t(RR, y+98, 'Left: for people who wanted to cut. Right: for people who wanted to send more.', 50, 480, SEC, 'r')
    y += 136
    for i, (name, a, ma, b, mb) in enumerate((
            ('Moral duty', 'duty_cut', 'our moral duty to help Ukrainians', 'duty_more', 'a moral duty to end the dying.'),
            ('Money at home', 'home_cut', 'not spending on Ukraine,', 'home_more', 'could have been directed toward domestic initiatives'),
            ('Giving up land', 'land_cut', 'severe human rights abuses in Russian-occupied areas', 'land_more', 'let go of some territory'))):
        if i:
            d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+70, name, 58, 760, RUST)
        t(C2, y+70, name, 58, 760, RUST)
        y = max(quote(L, y+152, Q[a], ma), quote(C2, y+152, Q[b], mb))+40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '3  How the AI had to talk to them, out of the same order', 74, 780)
    y = crop('like_you', L, y+132, (RR-L-48)/width_of('like_you'))[1]+50
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '4  A third moved toward the center: keep the aid as it is', 74, 780)
    t(RR, y+98, 'One square is one of 100 people', 50, 480, SEC, 'r')
    y += 128
    for who, k, p in (('With the AI that had both lists', 'people with the AI that had the two lists', 'percent'), ('With an AI told to confirm people in their view', 'people with the other AI', 'percent of these')):
        v = [float(r[p]) for r in M]
        m, s, w = [round(q) for q in v[:3]]
        need(m+s+w == 100 and all(abs(100*int(r[k])/sum(int(q[k]) for q in M)-float(r[p])) < .06 for r in M), 'the shares')
        z = t(L, y+116, f'{m} of 100', 132, 700, RUST, serif=True)
        t(L+z+36, y+116, who, 58, 650)
        t(RR, y+116, f'{s} stayed where they were, {w} moved away', 54, 480, SEC, 'r')
        for i in range(100):
            q = (L+i*34, y+150, L+i*34+28, y+206)
            if i < m:
                d.rectangle(q, fill=RUST)
            elif i < m+s:
                d.rectangle(q, fill=PALE)
            else:
                d.rectangle(q, fill=MUTE)
        y += 222
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Against it: both answers can be true, one is a share and one is a sum. The study says that all arguments were fact-checked.', SEC),
                   ('It was done to both sides alike. The AI went by each person’s answer on Ukraine, not by party. The researcher wanted to calm people. Most did not move.', SEC),
                   ('Source: Johannes Walter, ZEW, Mannheim, “Using AI Persuasion to Reduce Political Polarization”, Dec. 11, 2025, pages 5 to 7 and 28 to 34 of the file. The marks are ours.', MUTE)):
        y += 68
        t(L, y, s, 48, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
