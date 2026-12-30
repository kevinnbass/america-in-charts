"""Draws CARD.png and three previews: two entries cut out of a police glossary, who else is in it, and what was counted."""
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

    Q, N, A = table('quotations'), table('right_and_left_counted'), table('awards_to_the_training_program')
    words_of = {}
    for r in Q:
        words_of.setdefault(r['entry'], r)
    right, left = [sum(r['side'] == k for r in N) for k in ('right', 'left')]
    grant = [float(r['total on the award page']) for r in A if r['award'] == '2007MUBXK002']
    need((right, left, grant) == (19, 9, [4750000.0]), 'the numbers')
    need(all(any(k in r['words'] for r in Q) for k in ('about 100,000 members', 'does not imply a connection to illegal activity')), 'the words')

    def crop(name, key, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-46, round(z.height*(width-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+104
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='white')
        im.paste(z, (x+23, y+22))
        d.text((x+width-30, y+h-24), 'page '+words_of[key]['page of the book'], fill=MUTE, font=font(48, 500), anchor='rs')
        return y+h

    t(L, 200, 'A police book on terrorism:', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'Al Qaeda, and Gun Owners of America', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'A glossary for police from 2005 to 2007, paid for by the Justice Department. This copy was in the FBI’s files.', 64, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 672, '1  What the book says about a gun group and a political party', 74, 780, width=RR-L)
    w, x2 = 2400, 2590
    y1 = crop('gun_owners.png', 'Gun Owners of America', L, 724, w)
    t(x2, 860, f'${grant[0]/1e6:.2f} million', 150, 700, serif=True, width=RR-x2)
    for k, s in enumerate(('The Justice Department grant', 'named in the book, for the whole', 'police training program')):
        t(x2, 946+k*66, s, 58, 500, SEC, width=RR-x2)
    y = crop('constitution_party.png', 'Constitution Party', L, y1+30, w)
    t(x2, y1+176, f'{right} to {left}', 170, 700, serif=True, width=RR-x2)
    for k, s in enumerate(('The entries say “right-wing”, “far', f'right” or “extreme right” {right} times,', f'“left-wing” or “leftist” {left} times')):
        t(x2, y1+262+k*66, s, 58, 500, SEC, width=RR-x2)
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  Who else has an entry in the same book', 74, 780, width=RR-L)
    y += 142
    x2, w1 = 1840, 1660
    ROWS = ((('Al Qaeda', 'Al Qaeda', 'Islamic extremist anti-American organization', 'anti-American'),
             ('Aryan Nations', 'Aryan Nations', 'probably the best-known neo-Nazi group in the United States in recent times', 'neo-Nazi group')),
            (('The antiabortion movement', 'Antiabortion Movement', 'A very large movement dedicated to stopping the practice of abortion', 'A very large movement'),
             ('On the left: Animal Liberation Front', 'Animal Liberation Front', 'A clandestine animal rights extremist group', 'extremist group')),
            (('On the left: Anarchist Punks', 'Anarchist Punks', 'Disaffected youth, largely kids living on the streets', 'Disaffected youth,'),
             ('On the left: Earth Liberation Front', 'Earth Liberation Front', 'One of the most prolific clandestine terrorist groups functioning in the United States', 'terrorist groups')))
    for row in ROWS:
        low = y
        for x, (label, key, s, m) in zip((L, x2), row):
            r = words_of[key]
            need(r['words'] == s, 'words of '+key)
            z = t(x, y+78, label, 76, 800, RUST, width=w1-210)
            t(x+z+26, y+78, 'page '+r['page of the book'], 48, 500, MUTE)
            m = m if not s.startswith(m) else '“'+m
            m = m if not s.endswith(m) else m+'”'
            low = max(low, para(x, y+164, '“'+s+'”', 72, w1, 480, lh=1.2, mark=m))
        y = low-20
        if row is not ROWS[-1]:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    y += 24
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, size, col in (('The book says that an entry “does not imply a connection to illegal activity”.', 650, 62, INK),
                             ('It is about 20 years old, and no document I have shows that police still use it. The opinions in it are “those of the author”.', 450, 54, SEC),
                             ('Sources: the glossary, from FBI files published by the ACLU; USAspending. Every quotation with its page is on the page of this card.', 450, 48, MUTE)):
        y += 78
        t(L, y, s, size, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
