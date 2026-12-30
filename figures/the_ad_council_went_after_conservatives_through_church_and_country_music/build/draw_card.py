"""Draws CARD.png and three previews: a gift cut out of a tax return, three passages on whom the campaign wanted, and the three ways in."""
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

    G = {r['what']: r for r in table('quotations')}
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    need(N['of these, naming the right'] == '1' and N['of these, naming the left'] == '0', 'the count')
    has = lambda k, *w: [need(x.lower() in G[k]['exact words'].lower(), x) for x in w]
    has('the money', '$52 million')
    has('church', 'Should pro-lifers be pro-vaccine?')
    has('church, the partners', 'National Association of Evangelicals')
    has('country music', 'Academy of Country Music Awards', 'Eric Church, Ashley McBryde and Darius Rucker')
    has('cable news', 'Chris Christie', '31 placements', 'MSNBC and Fox News', '27.6 million people')

    def crop(name, x, y, width, pad=22, bg='white', cut=0):
        """a cut-out in a thin frame"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB').crop((0, 0, z.width, z.height-cut))
            w = width-2*pad-6
            z = z.resize((w, round(z.height*w/z.width)), Image.Resampling.LANCZOS)
        h = z.height+2*pad+6
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill=bg)
        im.paste(z, (x+3+pad, y+3+pad))
        return y+h

    t(L, 214, 'The Ad Council went after conservatives', 206, 600, serif=True, width=RR-L)
    t(L, 422, 'through church and country music', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'Its COVID vaccine campaign of 2021, “It’s Up to You”, raised more than $52 million.', 72, 450, SEC, width=RR-L)
    d.line((L, 592, RR, 592), fill=INK, width=4)
    t(L, 694, '1  A foundation paid to help conservative Christians “reimagine”', 78, 780, width=RR-L)
    t(L, 772, 'Cut out of the Fetzer Institute’s tax return, July 2021 to June 2022, in the IRS file', 52, 550, SEC, width=RR-L)
    y = crop('tax.png', L, 802, RR-L, cut=120)
    z = t(L-6, y+312, '$20,000', 320, 700, RUST, serif=True)
    x2 = round(L+z+90)
    para(x2, y+118, 'went to Redeeming Babel, the group behind the website Christians and the Vaccine. The Ad Council backed that website.', 64, RR-x2, 550, INK, serif=False, lh=1.25, mark='The Ad Council backed that website.')
    para(x2, y+308, f'{N["gift lines that name a vaccine"]} gift lines on US tax returns name a vaccine. This one names conservatives. None names liberals.', 54, RR-x2, 450, SEC, serif=False, lh=1.25)
    y += 424
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  The Ad Council and its partner say whom they wanted', 78, 780, width=RR-L)
    y += 144
    w1 = 2260
    t(L, y+44, 'The Ad Council’s chief executive, April 2021', 50, 550, SEC)
    a = crop('sherman.png', L, y+66, w1)
    t(L, a+66, 'The Ad Council’s own history of the campaign', 50, 550, SEC)
    a = crop('history.png', L, a+88, w1)
    x3 = L+w1+50
    t(x3, y+44, 'Its partner’s page, online on Dec. 30, 2026', 50, 550, SEC)
    b = crop('partner.png', x3, y+66, RR-x3, bg='#520e10')
    para(x3, b+74, 'The partner is the COVID Collaborative. In 2021 a Republican and a Democrat chaired it.', 50, RR-x3, 450, SEC, serif=False, lh=1.25)
    y = a+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '3  Three ways to reach them', 78, 780)
    y += 138
    for k, (head, s, m, who) in enumerate((('Church', 'A website with the video “Should pro-lifers be pro-vaccine?”', '“Should pro-lifers be pro-vaccine?”', 'With the National Association of Evangelicals and the company of Barack Obama’s former faith director'),
                              ('Country music', 'An ad at the Academy of Country Music Awards', 'Academy of Country Music Awards', 'With the singers Eric Church, Ashley McBryde and Darius Rucker'),
                              ('Cable news', 'A media tour with Chris Christie on Fox News and MSNBC', 'Chris Christie', '31 placements, about 27.6 million people by the Ad Council’s own estimate'))):
        t(L, y+78, head, 78, 800, RUST)
        z = para(780, y+76, s, 82, RR-780, 480, lh=1.2, mark=m)
        t(780, z-18, who, 54, 500, MUTE, width=RR-780)
        y = int(z+16)
        if k < 2:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    y += 6
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The $20,000 is the Fetzer Institute’s, not the Ad Council’s. An evangelical former pastor led the website himself.', SEC),
                   ('Conservatives were one group of several: the campaign began with Black and Hispanic Americans.', SEC),
                   ('The return’s “HELP” seems to be a slip for “HELD”. The yellow marks are ours. The return’s lines between the name and the purpose are left out.', MUTE),
                   ('Sources: IRS; Ad Council; COVID Collaborative; The Washington Post Magazine on the website of the campaign’s ad agency.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    y += 56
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
