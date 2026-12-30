"""Draws CARD.png and three previews: what the maker of a video told an awards jury, the entry of the year before, and four more entries."""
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
    E = {r['key']: r for r in table('entries')}
    silver = [r for r in E.values() if r['work'] == E['klan']['work'] and r['prize'] == 'Silver']
    views = Q['views'].split('drove ')[1].split('M views')[0]
    need(len(E) == 7 and len(silver) == 2 and views == '17', 'the tables')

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

    t(L, 190, 'Paramount compared Republicans to the Klan', 200, 600, serif=True, width=RR-L)
    t(L, 390, 'and won two prizes for it', 184, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'What the company wrote when it entered its work in the Shorty Awards, a contest for the best of social media.', 64, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 672, '1  What it told the jury about its video', 74, 780)
    y0 = 716
    end = crop('klan.png', L, y0, 2480)
    x, B1, B2 = 2570, 280, 720
    n = t(x, y0+B1, str(len(silver)), 330, 640, RUST, serif=True)
    t(x+n+40, y0+B1, 'silver prizes', 110, 640, RUST, serif=True, width=RR-x-n-40)
    t(x, y0+B1+100, 'in 2023, for this one video', 60, 600, SEC, width=RR-x)
    n = t(x, y0+B2, views, 330, 640, RUST, serif=True)
    t(x+n+40, y0+B2, 'million', 110, 640, RUST, serif=True, width=RR-x-n-40)
    t(x, y0+B2+100, 'views, by the company’s count', 60, 600, SEC, width=RR-x)
    y = crop('method.png', L, end+20, RR)+34
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  What it had told the jury of 2022 about Trump voters', 74, 780)
    y = crop('voters.png', L, y+134, RR)
    t(L, y+76, 'The entry for Jordan Klepper of The Daily Show, who interviews people at Trump rallies. It was a finalist.', 60, 550, SEC, width=RR-L)
    y += 110
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  Four more of its entries, and what they won', 74, 780)
    y += 130
    x2 = 1960
    GRID = ((('hungary', 'A film about Hungary', 'It goes “'+Q['fascism'].split(' to find')[0]+'”. CPAC is the big conference of American conservatives.', 'fascism fans'),
             ('course', 'A course for its staff', 'One of the lessons: “'+Q['stereotypes'].split(':')[0]+'”', '“Shattering Stereotypes”')),
            (('forum', 'A youth forum on mental health with the White House', '“'+Q['biden']+'”', 'Biden-Harris administration”'),
             ('brand', 'Paramount’s MTV group', 'Large Brand of the Year. The Klan video is on the list twice.', 'Large Brand of the Year.')))
    for row in GRID:
        low = y
        for x, (k, head, s, m) in zip((L, x2), row):
            w1 = 1820 if x == L else RR-x2
            n = t(x, y+80, E[k]['prize'], 68, 800, RUST)
            t(x+n+26, y+80, head, 56, 650, INK, width=w1-n-26)
            low = max(low, para(x, y+152, s, 60, w1, 480, lh=1.2, mark=m))
        y = low-24
        if row is not GRID[-1]:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    y += 4
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The Daily Show is comedy. The entry of 2022 speaks of “misinformed Americans”, not of every Trump voter.', 450, SEC),
                       ('Paramount, called ViacomCBS until February 2022, has had new owners since August 2025. The entries don’t name CBS News.', 450, SEC),
                       ('Sources: seven entries on shortyawards.com, seasons 14 and 15 and Impact Awards 7; Wikipedia. The marks are ours.', 450, MUTE)):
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
