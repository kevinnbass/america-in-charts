"""Draws CARD.png and three previews: a passage of a tax return, the two payments, the announcement, two more gifts and the count of the sides."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'

TITLE = 'Soros’s foundation paid $100,000', 'for lessons from “anti-right wing” activists'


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

    G = {(r['what'], r['document and place'].split(',')[0][-4:]): r for r in table('quotations')}
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    usd = lambda r: int(r['paid'].strip('$').replace(',', ''))
    play, pod, mag = [[r for k, r in G.items() if k[0] == w] for w in ('the playbook', 'the podcast', 'the socialist magazine')]
    total = sum(map(usd, play))
    need([usd(r) for r in play] == [45000, 55000] and f'${total:,}' == N['paid for the playbook'] and f'${sum(map(usd, pod)):,}' == N['paid for the podcast'], 'the sums')

    def crop(name, x, y, width, pad=24):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+4, y+4, x+width-4, y+z.height+2*pad-4), fill=z.getpixel((2, 2)))
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    size = 206
    while max(d.textlength(s, font=font(size, 600, True)) for s in TITLE) > RR-L:
        size -= 1
    t(L, 196, TITLE[0], size, 600, serif=True)
    t(L, 196+round(size*1.06), TITLE[1], size, 600, RUST, serif=True)
    t(L, 512, 'George Soros chaired it, at 25 hours a week. All of the money went to one progressive activist.', 72, 450, SEC, width=RR-L)
    rule(566)
    t(L, 672, '1  What the money was for, cut out of the foundation’s tax return for 2019', 78, 780, width=RR-L)
    y = crop('return.png', L, 716, RR-L)+38
    rule(y)
    t(L, y+106, '2  Paid in two years, for the same words', 78, 780)
    b, x0 = y+170, L+210
    for r, yr in zip(play, ('2018', '2019')):
        t(L, b+88, yr, 76, 650, SEC)
        w = round(1100*usd(r)/55000)
        d.rectangle((x0, b+10, x0+w, b+110), fill=RUST)
        t(x0+w+30, b+88, r['paid'], 76, 750)
        b += 136
    t(RR, y+396, f'${total:,}', 356, 700, RUST, a='r', serif=True)
    y = b+34
    rule(y)
    t(L, y+106, '3  In 2018 the foundation put it on its website, too', 78, 780)
    y1 = crop('announcement.png', L, int(y+150), 1880)
    x2 = 2070
    z = para(x2, y+226, 'It announced the gift itself, on July 26, 2018, among twelve fellows with $100,000 each.', 74, RR-x2, 500, SEC, serif=False)
    para(x2, z+36, 'We covered the activist’s name with the gray bar.', 50, RR-x2, 450, MUTE, serif=False)
    y = y1+38
    rule(y)
    t(L, y+106, '4  Two more gifts from Soros’s foundations', 78, 780)
    y += 140
    for sum_, when, q, m, who in ((N['paid for the podcast'], '2022 to 2024', '“to educate the public about communities of people negatively impacted by far-right and paramilitary-aligned sheriffs”', 'far-right and paramilitary-aligned sheriffs”', 'For a podcast'),
                          (mag[0]['paid'], '2024', '“to educate the general public on right-wing ideologies in the U.S. and their historical and intellectual roots”', 'right-wing ideologies', 'To the Jacobin Foundation. Jacobin is a socialist magazine.')):
        need(any(q.strip('“”').lower() in r['exact words'].lower() for r in pod+mag), q)
        t(L, y+84, sum_, 84, 800, RUST)
        t(L, y+158, when, 56, 600, SEC)
        z = para(720, y+80, q, 76, RR-720, 480, lh=1.2, mark=m)
        t(720, z-14, who, 52, 500, MUTE, width=RR-720)
        y = int(z+26)
        if m.startswith('far'):
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 6
    rule(y+8)
    y += 8
    t(L, y+106, f'5  Which side do {N["gift lines"]} lines of gifts name?', 78, 780, width=RR-L)
    A = [r for r in table('gift_lines_that_name_a_side') if r['side'].startswith('names')]
    k = [sum(r['what'] == w for r in A) for w in ('the playbook', 'the podcast on sheriffs', 'the socialist magazine', 'a college in Berlin, on Germany')]
    need(k == [3, 4, 1, 1] and len(A) == int(N['lines that name the right wing or far right']) == 9 and N['lines that name the left wing or far left'] == '0', 'nine and none')
    w = t(L, y+330, '9', 250, 700, RUST, serif=True)
    t(L+w+44, y+230, 'name the right wing or the far right', 66, 750)
    t(L+w+44, y+306, 'playbook 3, podcast 4, Jacobin 1, Germany 1', 54, 500, SEC)
    w = t(2060, y+330, '0', 250, 700, serif=True)
    t(2060+w+44, y+230, 'name the left wing or the far left', 66, 750, width=RR-2060-w-44)
    t(2060+w+44, y+306, 'four want “left-leaning activists” as partners', 54, 500, SEC, width=RR-2060-w-44)
    y += 380
    rule(y)
    for s, col in (('Another Soros foundation paid $200,000 in 2023 for “a critical view on trends from the left and right”.', SEC),
                   ('The playbook’s subject is authoritarianism. The purpose is a plan, and no document says that Soros himself chose the gift.', SEC),
                   ('A line is a gift paid or approved for later, so one gift can be on two. For 2016 to 2019 only one of the foundations has electronic returns.', SEC),
                   ('Sources: IRS, returns of the Open Society foundations, 2016 to 2025; the foundation’s website. The yellow marks are ours. In 1, the gray words are the IRS’s field names.', MUTE)):
        y += 66
        t(L, y, s, 50, 450, col, width=RR-L)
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
