"""Draws CARD.png and three previews: a payment cut out of a tax return, who the agency is, and whom the group paid most."""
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
    C = table('five_highest_paid_contractors')
    usd = lambda s: int(s.strip('$').replace(',', ''))
    paid = next(r['paid'] for r in C if r['contractor'] == 'BULLY PULPIT INTERACTIVE')
    need(usd(paid) == int(Q['the payment, how much']['exact words']), 'the payment')
    camp = float(N['dollars in those payments'].strip('$').replace(',', ''))

    def crop(name, x, y, w, pad=26):
        """a cut-out, w pixels wide with its frame; gives back its lower edge"""
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((w-2*pad, round(z.height*(w-2*pad)/z.width)), Image.Resampling.LANCZOS)
        low = y+z.height+2*pad
        d.rectangle((x, y, x+w, low), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, low-3), fill='#ffffff')
        im.paste(z, (x+pad, y+pad))
        return low

    t(L, 184, 'The group behind Republican Voters Against Trump', 190, 600, serif=True, width=RR-L)
    t(L, 386, 'paid Biden’s ad agency', 206, 600, RUST, serif=True)
    t(L, 510, 'The group is Bill Kristol’s Defending Democracy Together. The agency is Bully Pulpit Interactive.', 66, 450, SEC, width=RR-L)
    d.line((L, 558, RR, 558), fill=INK, width=4)

    t(L, 654, '1  The payment, cut out of the group’s tax return for 2021', 74, 780)
    cw, x = 1860, L+1860+100
    y = crop('paid', L, 700, cw)
    t(x, 930, paid, 320, 700, RUST, serif=True, width=RR-x)
    t(x, 1078, 'to Biden’s ad agency in 2021,', 84, 600, width=RR-x)
    t(x, 1178, 'for “advertising”', 84, 600, width=RR-x)
    cw, x = 2350, L+2350+80
    t(L, y+82, 'The same return lists the names that the group works under', 64, 600, SEC, width=RR-L)
    y = crop('names', L, y+118, RR-L)+56
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '2  “Biden’s ad agency”, in a trade publication two weeks after the 2020 election', 74, 780, width=RR-L)
    y0 = y+148
    y = crop('agency', L, y0, cw)
    t(x, y0+160, f'${camp/1e6:.1f} million', 170, 700, RUST, serif=True, width=RR-x)
    t(x, y0+250, 'to the agency in 2020,', 68, 600, width=RR-x)
    t(x, y0+332, 'from Biden’s campaign', 68, 600, width=RR-x)
    y0 = y+36
    y = crop('voters', L, y0, cw)
    para(x, y0+72, 'A partner of the agency, on the ads of Biden’s campaign. The 200,000 voters are the agency’s count.', 64, RR-x, 500, SEC, 1.3, False)
    t(L, y+76, 'AdExchanger, Nov. 17, 2020', 54, 500, MUTE)
    y += 124
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '3  Biden’s ad agency was the group’s second-highest-paid contractor in 2021. In 2023 Fox News was.', 74, 780, width=RR-L)
    t(L, y+178, 'The five highest-paid contractors on each tax return. All bars have one scale.', 60, 450, SEC, width=RR-L)
    NAME = {'LONGWELL PARTNERS INC': 'Longwell Partners', 'BULLY PULPIT INTERACTIVE': 'Bully Pulpit Interactive', 'NATIONAL CABLE COMMUNICATIONS': 'National Cable Communications', 'LAMAR TEXAS LIMITED PARTNERSHIP': 'Lamar Texas', 'FACEBOOK INC': 'Facebook', 'FOX NEWS NETWORK LLC': 'Fox News Network', 'GOOGLE LLC': 'Google', 'HAWK PARENT HOLDINGS LLC': 'Hawk Parent Holdings'}
    top, w = max(usd(r['paid']) for r in C), 1640
    y0 = y+270
    for x, year in ((L, '2021'), (RR-w, '2023')):
        t(x, y0, year, 76, 800)
        y = y0+16
        for r in (r for r in C if r['year'] == year):
            on = r['contractor'] in ('BULLY PULPIT INTERACTIVE', 'FOX NEWS NETWORK LLC')
            t(x, y+76, NAME[r['contractor']], 66, 700 if on else 500, RUST if on else INK)
            t(x+w, y+76, r['paid'], 70, 700, RUST if on else INK, 'r', serif=True)
            d.rectangle((x, y+100, x+round(w*usd(r['paid'])/top), y+130), fill=RUST if on else PALE)
            y += 130
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)
    need('Republicans, former Republicans, and conservatives' in Q['who they are']['exact words'], 'the website')
    for s, col in (('The people who run the group come from the right. Its website says: “We are Republicans, former Republicans, and conservatives”.', SEC),
                   ('The return says “advertising” and doesn’t say which ads the agency worked on. An ad agency takes many customers.', SEC),
                   ('Biden’s campaign paid for digital ads, so the price of the ads can be in its sum. Longwell Partners is the firm of the group’s executive director.', SEC),
                   ('Sources: tax returns at the IRS (data files, opened in a browser; address lines left out), Federal Election Commission, AdExchanger. Yellow is ours.', MUTE)):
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
