"""Draws CARD.png and three previews: what an award entry told its jury about June 8, 2025, and what the Associated Press reported from that day."""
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

    Q, C = {r['key']: r['exact words'] for r in table('quotations')}, {r['word']: r for r in table('words_counted')}
    need(len(Q) == 24 and '$4.1 Billion' in Q['assets'] and 'right-wing accounts' in Q['blame'], 'the tables')

    def crop(name, x, y, right, scale):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*scale), round(z.height*scale)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+20))
        return y+h

    one, two, big = 'Waymos burned. A health foundation blamed', '“right-wing accounts” for the story.', 210
    while max(d.textlength(s, font=font(big, 600, True)) for s in (one, two)) > RR-L:
        big -= 1
    t(L, 196, one, big, 600, serif=True)
    t(L, 404, two, big, 600, RUST, serif=True)
    t(L, 516, 'An award entry, written later, about June 8, 2025: a day of protests against immigration raids in Los Angeles.', 62, 450, SEC, width=RR-L)
    d.line((L, 562, RR, 562), fill=INK, width=4)
    t(L, 652, '1  What the foundation and its ad agency told an awards jury', 66, 780)
    k = .86
    end = crop('entry.png', L, 690, 2275, k)
    x, w = 2345, RR-2345
    y = 690
    t(x, y+138, '$4.1 billion', 190, 700, RUST, serif=True, width=w)
    y = para(x, y+222, 'and more in assets: the California Endowment, by its own website the largest private health foundation in the state', 54, w, 500, SEC, serif=False)+22
    for h1, body in (('A person in a toy’s costume', 'Labubu is a toy. The costume was at the Pride parade first, with stickers: “Steer Queer”, with the foundation’s branding.'),
                     ('“ICE out of LA”', 'Then the agency took it to the protest, with this sign.'),
                     ('What that was to show', '“the protests were not raucous, out of control, or violent”'),
                     ('The audience’s prize', '“Audience Honor in Use of Viral Content”, Shorty Impact Awards')):
        d.line((x, y-22, RR, y-22), fill=RULE, width=3)
        t(x, y+52, h1, 68, 780, width=w)
        y = para(x, y+128, body, 56, w, 480, SEC, serif=False)+40
    need(y-34 <= end+60, 'the right column')
    y = end+48
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+90, '2  What the Associated Press reported from the same day', 66, 780)
    y = crop('waymo.png', L, y+128, RR, 1)+30
    top, x2, wl = y, 1890, 1720
    for lab, key in (('Freeway', 'the freeway'), ('Thrown', 'what was thrown'), ('One arrest', 'one arrest'), ('Police chief', 'the police chief'), ('The police', 'the police')):
        t(L, y+56, lab, 54, 780, RUST)
        s = Q[key]
        s = {'the freeway': '“blocking off a major freeway”', 'the police chief': s,
             'what was thrown': 'Some protesters “'+''.join(s.partition('hurled')[1:])+'”'}.get(key, '“'+s+'”')
        need(s.removeprefix('Some protesters ').strip('“”') in Q[key].strip('“”'), key)
        y = para(L+370, y+56, s, 58, wl-370, 480, lh=1.16)-26
        if lab != 'The police':
            d.line((L, y, L+wl, y), fill=RULE, width=3)
    left = y
    y = top
    t(x2, y+56, 'How often a word is in the text', 54, 780)
    c1, c2 = 2960, 3400
    t(c1, y+122, 'award entry', 46, 550, SEC, 'm')
    t(c2, y+122, 'AP report', 46, 550, SEC, 'm')
    y += 140
    for v in ('fire', 'police', 'violent', 'peaceful'):
        d.line((x2, y, RR, y), fill=RULE, width=3)
        t(x2, y+70, v, 58, 550, serif=True)
        for c, col in ((c1, 'award entry'), (c2, 'Associated Press report')):
            n = C[v][col]
            t(c, y+72, n, 66, 780, RUST if n == '0' else INK, 'm')
        y += 88
    d.line((x2, y, RR, y), fill=RULE, width=3)
    t(x2, y+76, 'Both in one line of L.A. TACO, a local news site', 54, 780, width=RR-x2)
    y = crop('taco.png', x2, y+104, RR, (RR-x2-46)/3340)
    y = max(left, y)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('Against a big reading: there were peaceful people, too, and the entry speaks of families at City Hall. The police used tear gas.', 500, INK),
                       ('The foundation didn’t send the costume to the protest. By the entry, it was a “spur-of-the-moment idea” of the agency’s.', 500, INK),
                       ('Sources: the entry at shortyawards.com, calendow.org, the AP in Fortune, lataco.com. Cut from the saved pages; the marks are ours.', 450, MUTE)):
        y += 64
        t(L, y, s, 52, wt, col, width=RR-L)
    y += 50
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
