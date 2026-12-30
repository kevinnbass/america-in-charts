"""Draws CARD.png and three previews: a sentence and a headline cut out of a memo and its slides, both parties staying home, the seven places of the word, and Carville in 2025."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#f6df8e'
TITLE = 'James Carville’s group wanted', 'to “demoralize” Republican voters'
MONTH = {'07': 'July', '08': 'Aug.', '09': 'Sept.', '11': 'Nov.', '12': 'Dec.'}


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

    Q = {}
    for r in table('quotations'):
        Q.setdefault(r['what'], r['exact words'].replace("'", '’'))
    S, N = table('all_7_times'), {r['what']: r['count'] for r in table('what_was_counted')}
    need(len(S) == 7 == int(N['demoralize and its forms']) == int(N['of these, about Republicans']) and N['of these, about Democrats'] == '0' and N['documents'] == '14', 'seven of seven')

    def says(what, s):
        need(s in Q[what], what)
        return '“'+s+'”'

    def crop(name, x, y, width, pad=30):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+4, y+4, x+width-4, y+z.height+2*pad-4), fill=z.getpixel((2, 2)))
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    size = 214
    while max(d.textlength(s, font=font(size, 600, True)) for s in TITLE) > RR-L:
        size -= 1
    t(L, 200, TITLE[0], size, 600, serif=True)
    t(L, 200+round(size*1.05), TITLE[1], size, 600, RUST, serif=True)
    t(L, 548, 'The group is Democracy Corps. He founded it with the pollster Stanley Greenberg.', 72, 450, SEC, width=RR-L)
    rule(602)
    t(L, 712, '1  Cut out of their memo of August 3, 2018, three months before the midterms', 78, 780, width=RR-L)
    y = crop('memo.png', L, 758, RR-L)
    y += 190
    k = 190
    s = says('the sentence on the card', 'persuade, demoralize and fracture the base further')
    while d.textlength(s, font=font(k, 700, True)) > RR-L:
        k -= 1
    t(L, y, s, k, 700, RUST, serif=True)
    y += 74
    t(L, y+62, 'And the headline of a slide that went with it', 58, 600, SEC)
    y = crop('slide.png', L, y+92, RR-L, 24)+40
    rule(y)
    t(L, y+106, '2  When Republicans stay home, it’s an opportunity. When Democrats stay home, it’s a danger.', 78, 780, width=RR-L)
    x2, w1, low = 1880, 1620, 0
    for x, head, col, what, s, m, who in (
            (L, 'Republicans', RUST, 'Republicans who stay home', 'They will not be persuaded to vote for a Democrat, but they could stay home in November.', 'they could stay home in November.”', 'Memo on secular conservatives, August 7, 2018'),
            (x2, 'Democrats', BLUE, 'Democrats who stay home', 'their strongest supporters, who are at risk of staying home on election day', 'at risk of staying home on election day”', 'Greenberg in The Hill, May 18, 2018')):
        t(x, y+226, head, 78, 800, col)
        z = para(x, y+336, says(what, s), 86, w1, 500, lh=1.18, mark=m)
        t(x, z-2, who, 52, 500, MUTE, width=w1)
        low = max(low, z+44)
    y = int(low)
    rule(y)
    t(L, y+106, '3  “Demoralize” and its forms, in 14 memos and slide decks of 2018', 78, 780, width=RR-L)
    y += 150
    t(L, y+340, str(len(S)), 430, 700, RUST, serif=True)
    t(L, y+440, 'times about', 60, 600, SEC)
    t(L, y+520, 'Republicans', 60, 800, RUST)
    t(L+460, y+340, N['of these, about Democrats'], 430, 700, serif=True)
    t(L+460, y+440, 'times about', 60, 600, SEC)
    t(L+460, y+520, 'Democrats', 60, 800, BLUE)
    b = y
    for r in S:
        k = r['day'].split('-')
        t(1080, b+66, f'{MONTH[k[1]]} {int(k[2])}', 56, 700)
        t(1310, b+66, r['kind'], 56, 450, SEC)
        s = '“'+r['exact words']+'”'
        t(1540, b+66, s, 70, 500, serif=True, width=RR-1540)
        b += 92
        if r is not S[-1]:
            d.line((1080, b-1, RR, b-1), fill=RULE, width=3)
    y = b+24
    rule(y)
    t(L, y+106, '4  James Carville on Republicans, on his podcast in September 2025', 78, 780)
    s, k = says('Carville in 2025', 'anything we can do to demoralize them is really good politics'), 150
    while d.textlength(s, font=font(k, 700, True)) > RR-L-10:
        k -= 1
    para(L, y+264, s, k, RR-L, 700, mark='demoralize them')
    y += 330
    rule(y)
    y += 10
    for s, size, col in (('The group wanted votes, too: the memo says “persuade” first. It put its memos on its own website.', 60, SEC),
                         ('They are advice and name no ad that came of them. Two of the seven places say that the GOP is demoralized already.', 60, SEC),
                         ('Carville signed the memo in 1. Greenberg signed the one on secular conservatives and those of November without him.', 60, SEC),
                         ('Sources: Democracy Corps, 11 memos and 3 slide decks, July to December 2018, maybe not all of that year; AlterNet, Sept. 11, 2025. The yellow is ours.', 50, MUTE)):
        y += 78
        t(L, y, s, size, 450, col, width=RR-L)
    y += 54
    need(y <= W*1.2, f'too tall {y}')
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
