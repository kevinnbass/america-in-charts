"""Draws CARD.png and three previews: what each group with a conservative name got, and one purpose cut out of a tax return."""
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


def num(s):
    return int(s.strip('$').replace(',', ''))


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

    Q = {r['what']: r for r in table('quotations')}
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    need(len({r['address on the return'] for r in table('returns_of_the_foundation') if r['year'] == '2016'}) == 1, 'the address')
    G = [(r['group'], num(r['paid']), int(r['gifts']), r['first year'], r['last year']) for r in table('sum_for_each_group')]
    total, given, left = num(N['dollars to groups with conservative names']), num(N['dollars in these gifts']), num(N['dollars to groups with progressive names'])
    need(sum(g[1] for g in G) == total and f'{total/1e6:.1f}' == '23.5', 'the sum')
    net = G[0]
    cents = round(net[1]/num(N['contributions the Conservative Energy Network reported'])*100)

    t(L, 192, 'A climate foundation paid groups', 206, 600, serif=True, width=RR-L)
    t(L, 404, 'with conservative names $23.5 million', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 520, f"The Energy Foundation in San Francisco, 2015 to 2025: {N['gifts to groups with conservative names']} gifts, added up from its 11 tax returns.", 66, 450, SEC, width=RR-L)
    d.line((L, 570, RR, 570), fill=INK, width=4)

    need(.7 < net[1]/total < .75, 'almost three quarters')
    t(L, 672, '1  Almost three quarters went to one group', 74, 780)
    y, x0, full = 700, 1530, 1150
    for i, (k, v, n, a, b) in enumerate(G):
        y += 112
        t(L, y, k, 76, 680 if i == 0 else 520, serif=True, width=x0-L-40)
        w = max(6, round(full*v/G[0][1]))
        d.rectangle((x0, y-66, x0+w, y+12), fill=RUST)
        s = f'${v/1e6:.1f} million' if v >= 1e6 else f'${v:,}'
        z = t(x0+w+28, y, s, 76, 700, RUST, serif=True)
        when = f'{a} to {b}' if a != b else a
        if i == 0:
            d.text((x0+34, y-8), f'{cents} cents of every dollar in its contributions', fill='#ffffff', font=font(50, 650), anchor='ls')
            need(d.textlength(f'{cents} cents of every dollar in its contributions', font=font(50, 650)) < w-60, 'the words in the bar')
        t(x0+w+28+z+34, y, when, 50, 450, MUTE, width=RR-x0-w-62-z)
        d.line((L, y+36, RR, y+36), fill=RULE, width=3)
    y += 124
    t(L, y, 'For comparison: names with “Progress”', 76, 520, SEC, serif=True, width=x0-L-40)
    w = round(full*left/G[0][1])
    d.rectangle((x0, y-66, x0+w, y+12), fill='#a39d8f')
    t(x0+w+28, y, f'${left/1e6:.1f} million', 76, 700, SEC, serif=True)
    t(x0+w+500, y, f"{N['gifts to groups with progressive names']} gifts, with “Progressive” counted, too", 50, 450, MUTE, width=RR-x0-w-500)
    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '2  A sister fund of the foundation wrote the word down', 74, 780)
    t(L, y+178, 'What a gift to the Christian Coalition was for, cut out of the fund’s tax return for 2016', 58, 500, SEC, width=RR-L)
    y0, cw = int(y+216), 2500
    with Image.open(ROOT/'build/crops/purpose.png') as z:
        z = z.convert('RGB')
        z = z.resize((cw-60, round(z.height*(cw-60)/z.width)), Image.Resampling.LANCZOS)
    y1 = y0+z.height+56
    d.rectangle((L, y0, L+cw, y1), fill='#bdb6a6')
    d.rectangle((L+3, y0+3, L+cw-3, y1-3), fill='#ffffff')
    im.paste(z, (L+30, y0+28))
    x, w = L+cw+80, RR-L-cw-80
    t(x, y0+170, Q['the sister fund']['paid'], 230, 700, RUST, serif=True, width=w)
    para(x, y0+272, 'from the Green Tech Action Fund, at the same address as the Energy Foundation. This gift is not in the $23.5 million.', 60, w, 500, SEC, lh=1.3, serif=False)
    need('REDUCE GLOBAL GREENHOUSE GAS EMISSIONS' in Q['what the sister fund is for']['exact words'], 'the sister fund')
    para(x, y0+650, 'The fund was there to “reduce global greenhouse gas emissions”.', 60, w, 500, SEC, lh=1.3, serif=False)
    y = y1+116
    t(L, y, f"The Energy Foundation never writes “conservative” in the purposes of its {N['gifts to groups with conservative names']} gifts. The usual words:", 60, 600, width=RR-L)
    y += 116
    q = 'to support education and outreach to build a clean energy future'
    need(q.upper() == Q['the usual purpose']['exact words'], 'the usual purpose')
    para(L, y, '“'+q+'”', 100, RR-L, 500, mark='“'+q+'”', lh=1.0)
    y += 70
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Conservatives can be for clean energy, and many are. The gifts are in public tax returns.', SEC),
                   (f'It’s a small part of what the foundation gave in these years: about {round(total/given*100)} cents of every dollar.', SEC),
                   (f"We counted names, not views. Without the Evangelical Environmental Network it is ${num(N['the same without the Evangelical Environmental Network'])/1e6:.1f} million.", SEC),
                   ('The Christian Coalition is two groups: a charity got the $1.9 million, and a second one, which isn’t a charity, got the $79,000.', SEC),
                   ('Sources: tax returns at the IRS for 2015 to 2025. They are data files, so the cut-out shows one opened in a browser. Yellow is ours.', MUTE)):
        y += 74
        t(L, y, s, 56, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
