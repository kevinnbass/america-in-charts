"""Draws CARD.png and three previews: a purpose cut out of a tax return, how many gifts name which side, and what the group reported."""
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

    Q = {r['what']: r for r in table('quotations')}
    N = {r['what']: r['count'] for r in table('what_was_counted')}

    def usd(k):
        return int(Q[k]['paid'].strip('$').replace(',', ''))

    a, b = usd('the gift of 2021'), usd('the gift of 2022')
    need(Q['the gift of 2021']['exact words'] == Q['the gift of 2022']['exact words'], 'the same purpose twice')
    million = f"{int(N['gift lines in the electronic tax returns'].replace(',', ''))/1e6:.1f} million"

    t(L, 178, '“Conservative influencers”: on two tax returns.', 172, 600, serif=True, width=RR-L)
    t(L, 386, '“Liberal influencers”: on none.', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 506, f'The words of a nonprofit called Unite America, and a search of {million} gifts on American tax returns.', 66, 450, SEC, width=RR-L)
    d.line((L, 558, RR, 558), fill=INK, width=4)

    t(L, 658, '1  What the money was for, cut out of the tax return for 2021', 74, 780)
    y0, cw = 706, 2420
    with Image.open(ROOT/'build/crops/purpose.png') as z:
        z = z.convert('RGB')
        z = z.resize((cw-60, round(z.height*(cw-60)/z.width)), Image.Resampling.LANCZOS)
    y1 = y0+z.height+56
    d.rectangle((L, y0, L+cw, y1), fill='#bdb6a6')
    d.rectangle((L+3, y0+3, L+cw-3, y1-3), fill='#ffffff')
    im.paste(z, (L+30, y0+28))
    x, w = L+cw+90, RR-L-cw-90
    t(x, y0+190, f'${a:,}', 230, 700, RUST, serif=True, width=w)
    t(x, y0+284, 'in 2021', 64, 600)
    t(x, y0+500, f'${b:,}', 230, 700, RUST, serif=True, width=w)
    t(x, y0+594, 'in 2022, for the same words', 64, 600, width=w)
    d.line((x, y0+664, RR, y0+664), fill=RULE, width=4)
    t(x, y0+752, 'Paid by Unite America', 60, 500, SEC, width=w)
    t(x, y0+832, 'to Secure Democracy, a', 60, 500, SEC, width=w)
    t(x, y0+912, 'group on voting laws.', 60, 500, SEC, width=w)
    y = y1+84
    t(L, y, 'A validator is somebody you already trust, who tells you that a thing is fine.', 64, 600, SEC, width=RR-L)
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, f'2  Only the “conservative influencers” turn up in {million} gifts', 74, 780, width=RR-L)
    y += 150
    for k in ('conservative influencers', 'liberal influencers', 'progressive influencers', 'Democratic influencers', 'Republican influencers', 'influencers'):
        n, y = int(N[k]), y+112
        on, whole = 0 < n < 10, k == 'influencers'
        t(L, y, 'any “influencers” at all' if whole else f'“{k}”', 92, 680 if on else 500, SEC if whole else INK, serif=True)
        for i in range(n if on else 0):
            d.ellipse((1500+i*116, y-72, 1588+i*116, y+16), fill=RUST)
        if n == 0:
            d.line((1500, y-28, 1588, y-28), fill='#bdb6a6', width=7)
        t(2130, y+4, str(n), 112, 700, RUST if on else SEC if whole else MUTE, 'r', serif=True)
        t(2180, y, 'gifts, both by Unite America' if on else 'gifts, for health, children, business and more' if whole else 'gifts', 60, 600 if on else 500, INK if on else SEC, width=RR-2180)
        d.line((L, y+36, RR, y+36), fill=RULE, width=3)
    y += 76
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '3  What Secure Democracy reported, and who else paid it', 74, 780, width=RR-L)
    y += 146
    p1, p2 = usd('polling firm 1'), usd('polling firm 2')
    s1, s2 = usd('money from the Sixteen Thirty Fund'), usd('money for a super PAC')
    need('We advocated and helped pass legislation and supported Executive Orders that expanded the ballot casting choice in CT, FL, GA, KY, MI, MN, NE and OH.' == Q['what Secure Democracy did']['exact words'], 'eight states')
    ROWS = (('8 states', '2020', '“advocated and helped pass legislation and supported Executive Orders that expanded the ballot casting choice”', 'expanded the ballot casting choice”', 'Connecticut, Florida, Georgia, Kentucky, Michigan, Minnesota, Nebraska and Ohio'),
            (f'${(p1+p2)/1e6:.1f} million', '2021', 'paid to two polling firms for “Polling & Surveys”', '', f'Ragnar Research Partners ${p1:,}, Tyson Group ${p2:,}'),
            (f'${s1:,}', '2020', 'received from the Sixteen Thirty Fund', '', f'That year the fund also gave ${s2/1e6:.1f} million to Priorities USA Action, a super PAC for the Democrats.'))
    for r in ROWS:
        t(L, y+82, r[0], 84, 800, RUST, width=640)
        t(L, y+150, r[1], 56, 600, SEC)
        q = para(800, y+82, r[2], 76, RR-800, 480, lh=1.16, mark=r[3])
        t(800, q-10, r[4], 56, 500, MUTE, width=RR-800)
        y = max(q+24, y+176)
        if r is not ROWS[-1]:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 6
    y += 14
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in ((f'The ${a+b:,} was for five kinds of work, and the returns don’t say how much went to which.', SEC),
                   ('Unite America says that it strengthens nonpartisan groups. Secure Democracy credits its “non-partisan advocacy”.', SEC),
                   (f"One search word proves little: a looser rule finds {N['right, by the looser rule']} gifts on the right and {N['left, by the looser rule']} on the left.", SEC),
                   (f"Other gifts name no side: {Q['left, no side named, 1']['paid']} in 2018, for work with “{Q['left, no side named, 1']['exact words']}”.", SEC),
                   ('The eight states are from 2020, before these gifts. No return says that Unite America’s money paid the polling firms.', SEC),
                   ('Sources: tax returns at the IRS, sent in from Nov. 2016 to Nov. 2026. They are data files, so the cut-out shows one opened in a browser. Yellow is ours.', MUTE)):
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
