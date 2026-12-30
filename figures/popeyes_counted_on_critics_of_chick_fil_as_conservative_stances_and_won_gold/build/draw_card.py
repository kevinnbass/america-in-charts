"""Draws CARD.png and three previews: what Popeyes and its agency told an awards jury, five steps in their words, and the visits to three chains."""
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
    E = table('entries')
    V = table('visits')
    N = {r['what is counted']: r['Restaurants'] for r in table('words_in_the_three_entries')}
    first, gold = sum(r['prize'] == 'Winner' for r in E), sum(r['prize'].startswith('Gold') for r in E)
    need((len(E), first, gold) == (3, 1, 2), 'the tables')

    def crop(name, x, y, right):
        """a cut-out at its own size in a thin frame"""
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        need(x+23+z.width+20 <= right, 'too wide: '+name)
        h = z.height+36
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+18))
        return y+h

    t(L, 190, 'Popeyes counted on critics of Chick-fil-A’s', 200, 600, serif=True, width=RR-L)
    t(L, 390, '“conservative stances” and won gold', 200, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'What Popeyes and its ad agency GSD&M wrote for the jury of the Shorty Awards of 2020, a contest for the best of social media.', 64, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 672, '1  What they told the jury about Chick-fil-A’s customers', 74, 780)
    y0 = 716
    end = crop('stances.png', L, y0, 2480)
    x, B1, B2 = 2570, 420, 1080
    n = t(x, y0+B1, str(first), 400, 640, RUST, serif=True)
    t(x+n+40, y0+B1, 'first prize', 124, 640, RUST, serif=True, width=RR-x-n-40)
    t(x, y0+B1+104, E[0]['category'], 60, 600, SEC, width=RR-x)
    n = t(x, y0+B2, str(gold), 400, 640, RUST, serif=True)
    t(x+n+40, y0+B2, 'golds', 124, 640, RUST, serif=True, width=RR-x-n-40)
    t(x, y0+B2+104, E[1]['category'], 60, 600, SEC, width=RR-x)
    t(x, y0+B2+184, E[2]['category'], 60, 600, SEC, width=RR-x)
    t(L, end+78, 'The marked sentences stand in all three entries. “Their conservative stances” are Chick-fil-A’s.', 60, 550, SEC, width=RR-L)
    y = end+114
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  How they went about it, in the entry’s own words', 74, 780)
    y += 130
    x2 = 1860
    w1 = x2-L-90
    GRID = ((('They listened', '“'+Q['listening']+'”', 'listening carefully'),
             ('They got ready', '“'+Q['code orange']+'”', '“Code Orange,')),
            (('They waited', '“'+Q['moment']+'”', 'right moment.”'),
             ('They answered', Q['answer']+' Two words, none about politics.', Q['answer'])))
    for row in GRID:
        low = y
        for x, (head, s, m) in zip((L, x2), row):
            t(x, y+80, head, 66, 800, RUST)
            low = max(low, para(x, y+160, s, 70, w1 if x == L else RR-x2, 480, lh=1.2, mark=m))
        y = low-30
        d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    t(L, y+80, 'They came back, on National Sandwich Day', 66, 800, RUST)
    s = Q['sunday'].split('(which was ')[1].split(')')[0]
    y = para(L, y+160, '“'+s+'”', 70, RR-L, 480, lh=1.2, mark='delighted Twitter once again”')-26
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  Visits went up at Popeyes, and a little at Chick-fil-A, too', 74, 780)
    t(L, y+178, 'Change in visits, the week after the tweets against the week before. A study with data from 45 million smartphone users.', 60, 450, SEC, width=RR-L)
    y += 214
    zero, unit = 760, 42
    for r in V:
        v = int(r['change in visits, percent'])
        t(L, y+76, r['chain'], 70, 700)
        a, b = sorted((zero, zero+v*unit))
        d.rectangle((a, y+12, b, y+96), fill=RUST if v == max(int(k['change in visits, percent']) for k in V) else '#9a9384')
        t(max(b, zero)+30, y+80, ('about ' if v < 0 else '')+f'{v:+d}%'.replace('-', '−'), 84, 640, RUST if b-a > 900 else INK, serif=True)
        y += 116
    d.line((zero, y-3*116, zero, y-6), fill=INK, width=4)
    y += 14
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in ((f"The stances are one sentence of the entry, {N['words of the sentence on the stances']} of its {N['all words of the entry']} words. The entry also credits the taste of the sandwich and its fans.", 450, SEC),
                       ('It doesn’t say which stances it means. The study doesn’t say that politics brought in the visitors.', 450, SEC),
                       ('The agency and Popeyes entered together. The entry doesn’t say that the Sunday was picked because of the stances.', 450, SEC),
                       ('Sources: three entries on shortyawards.com, 12th season; Chicago Booth Review, Sept. 23, 2022. The marks are ours.', 450, MUTE)):
        y += 74
        t(L, y, s, 56, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+48)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
