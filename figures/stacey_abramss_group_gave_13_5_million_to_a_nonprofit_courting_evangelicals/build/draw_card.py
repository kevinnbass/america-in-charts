"""Draws CARD.png and three previews from the tables and the cut-out passages: Fair Fight Action's gifts and the campaign for evangelicals."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST, GRAY, EDGE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#b9b2a2', '#bdb6a6'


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
    N = {r['what']: float(r['number']) for r in table('counted')}
    years = table('gifts_by_year')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right, pad=30):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            k = SCALE[name]
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        need(x+pad+z.width <= right, 'the cut-out is too wide: '+name)
        h = z.height+2*pad
        d.rectangle((x, y, right, y+h), fill=EDGE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+pad, y+pad))
        return y+h

    SCALE = {'plan': .985, 'states': .985, 'third': .985, 'ads': .775}
    size = 230
    while max(d.textlength(s, font=font(size, 600, True)) for s in ('Stacey Abrams’s group gave $13.5 million', 'to a nonprofit courting evangelicals')) > RR-L:
        size -= 1
    t(L, 206, 'Stacey Abrams’s group gave $13.5 million', size, 600, serif=True)
    t(L, 416, 'to a nonprofit courting evangelicals', size, 600, RUST, serif=True)
    t(L, 526, 'From Fair Fight Action, which Abrams founded, to Public Democracy America, 2020 to 2023', 66, 450, SEC, width=RR-L)
    d.line((L, 574, RR, 574), fill=INK, width=4)

    # 1: the plan
    t(L, 670, '1  The plan, cut out of the campaign’s launch press release', 70, 780)
    t(L, 748, 'August 3, 2022. The nonprofit launched the campaign together with an evangelical group.', 54, 500, SEC, width=RR-L)
    y = crop('plan', L, 786, RR)
    y = crop('states', L, y+22, RR)
    y = crop('third', L, y+22, RR)
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: the money
    total = N['dollars from Fair Fight Action, 2020 to 2023']
    need(total == sum(int(r['dollars from Fair Fight Action']) for r in years), 'the sum')
    t(L, y+96, '2  The money, from the tax returns', 70, 780)
    t(L, y+318, f'${total:,.0f}', 220, 700, RUST, serif=True, width=1190)
    for i, (s, w, c) in enumerate((('from Fair Fight Action in four years,', 500, SEC), ('listed as general support', 500, SEC))):
        t(L, y+400+i*70, s, 56, w, c)
    for i, (c, s) in enumerate(((RUST, 'from Fair Fight'), (GRAY, 'from everybody else'))):
        d.rectangle((L, y+534+i*72, L+50, y+584+i*72), fill=c)
        t(L+74, y+577+i*72, s, 54, 600, INK)
    x0, x1 = 1590, 2900
    k = (x1-x0)/max(int(r['all gifts that the nonprofit received']) for r in years)
    yy = y+140
    for r in years:
        g, a = int(r['dollars from Fair Fight Action']), int(r['all gifts that the nonprofit received'])
        if r['year'] == '2022':
            d.line((1390, yy+18, RR, yy+18), fill=MUTE, width=3)
            s = 'December 2021: Abrams resigns as chair'
            e = d.textlength(s, font=font(50, 600))
            d.rectangle((x0-12, yy-14, x0+e+22, yy+50), fill=PAPER)
            t(x0, yy+36, s, 50, 600, SEC)
            yy += 76
        t(1390, yy+82, r['year'], 64, 750)
        d.rectangle((x0, yy+6, x0+round(k*g), yy+106), fill=RUST)
        d.rectangle((x0+round(k*g)+3, yy+6, max(x0+round(k*a), x0+round(k*g)+6), yy+106), fill=GRAY)
        x = x0+round(k*a)+34
        t(x, yy+52, f'${g:,}', 62, 780, RUST)
        t(x, yy+106, f'of ${a:,}', 50, 500, SEC)
        yy += 132
    y = max(yy, y+680)+30
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3: the ads
    t(L, y+96, '3  The ads, in its own report after the election', 70, 780)
    t(RR, y+96, 'Press release of November 9, 2022', 54, 500, SEC, 'r')
    y = crop('ads', L, y+134, RR)
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The gifts were general support for the nonprofit. Its tax returns for 2021 to 2023 don’t name the campaign.', SEC),
                 ('An evangelical minister led the campaign, and it called itself nonpartisan.', SEC),
                 ('Sources: tax returns in the IRS archive; two press releases on evangelicalsfordemocracy.org; InfluenceWatch. The marks are ours.', MUTE)):
        y += 72
        t(L, y, s, 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
