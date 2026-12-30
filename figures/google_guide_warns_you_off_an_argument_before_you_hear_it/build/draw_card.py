"""Draws CARD.png and three previews: a page of the guide with its marked passage, the three steps of prebunking and what the guide says about trust."""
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

    Q = {r['what']: r for r in table('passages')}

    def words(k, part=None):
        s = Q[k]['exact words']
        need(part is None or part in s, 'words of '+k)
        return '“'+(part or s).replace("'", '’')+'”'

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (width-6)/z.width
            z = z.resize((width-6, round(z.height*k)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+6), fill='#bdb6a6')
        im.paste(z, (x+3, y+3))
        return y+z.height+6

    t(L, 200, 'Google’s guide warns you off', 236, 600, serif=True, width=RR-L)
    t(L, 430, 'an argument before you hear it', 236, 600, RUST, serif=True, width=RR-L)
    t(L, 542, '“A Practical Guide to Prebunking Misinformation”, 2022, by Cambridge University, a team at Google and the BBC’s charity.', 58, 450, SEC, width=RR-L)
    d.line((L, 586, RR, 586), fill=INK, width=4)

    # left: the box of page 8, right: the three steps and one goal
    w1, x2 = 2210, 2390
    w2 = RR-x2
    t(L, 686, '1  Its example: a petition. The facts can wait.', 80, 780, width=w1)
    low = crop('petition.png', L, 726, w1)
    t(L, low+62, 'Page 8 of the guide. The marks are ours.', 48, 450, MUTE)
    t(x2, 686, '2  How prebunking works', 80, 780, width=w2)
    y = 726
    for big, k, part in (('A warning', 'step 1, the warning', None),
                         ('A weak dose', 'step 2, the weak dose', None),
                         ('Before you’re convinced', 'step 3, when', None)):
        t(x2, y+122, big, 124, 700, RUST, serif=True, width=w2)
        y = para(x2, y+220, words(k, part)+(', and '+words('step 2, the answer') if big == 'A weak dose' else ''), 72, w2, 480, lh=1.2)
        t(x2, y-6, 'Page '+Q[k]['page'], 48, 450, MUTE)
        y += 34
        d.line((x2, y, RR, y), fill=RULE, width=3)
        y += 14
    t(x2, y+100, 'One of its goals', 80, 780, width=w2)
    y = para(x2, y+196, words('one of the goals'), 72, w2, 480, lh=1.2, mark='“change their perceptions')
    t(x2, y-6, 'Page '+Q['one of the goals']['page'], 48, 450, MUTE)
    need(y < low+62, 'right side too long')

    y = low+104
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '3  And if you don’t trust them?', 80, 780)
    a = crop('partner.png', x2-1210, y+142, RR-x2+1210)
    b = para(L, y+232, 'The warning can come from somebody you like.', 88, 1040, 600, lh=1.16)
    t(L, b+4, 'Page 20 of the guide', 48, 450, MUTE)
    y = max(a, b+30)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The petition is the guide’s example of a false claim, and we don’t say that the petition is right. “Without necessarily debating the facts” is about that one claim.', SEC),
                   ('Elsewhere the guide speaks of '+words('against us: refutation', 'a refutation grounded in specific facts')+' (page 23) and says '+words('against us: openness', 'be transparent about where your information comes from')+' (page 30).', SEC),
                   ('In a study of 2022, five videos on manipulation tricks ran as ads on YouTube. People got better at spotting such tricks (page 13).', SEC),
                   ('Source: University of Cambridge, Jigsaw (Google) and BBC Media Action, “A Practical Guide to Prebunking Misinformation”, 2022. The address is on the page.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
