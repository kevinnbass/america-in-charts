"""Draws CARD.png and three previews: a radio station's line on 76 Republicans, its question to conservatives two months later, and what became of the rule."""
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

    Q, N, M = {r['what']: r['exact words'] for r in table('quotations')}, {r['what']: r['count'] for r in table('what_was_counted')}, table('the_money')
    usd = lambda r: int(r['cash to WITF'].strip('$').replace(',', ''))
    years = sorted({(r['year from'], r['year to']) for r in M})
    cash = [sum(usd(r) for r in M if r['year from'] == a) for a, b in years]
    listed = N["Republican lawmakers on the list, the station's own number"]
    need(listed == '76' and sum(cash) == 5765422 == int(N['dollars in these grants'].strip('$').replace(',', '')) and len(years) == 4, 'the numbers')
    need('lose your trust?' in Q['the question'] and 'any story' in Q['the rule'] and 'only on stories' in Q['the rule cut back'] and 'mainly' in Q['the rule today'] and 'as context' in Q['the rule today, outside them'] and Q['the rule'].count('any story that quotes a lawmaker') == Q['the rule cut back'].count('only on stories that are about elections, voting or democracy') == 1, 'the words')

    def frame(names, y, width):
        """cut-outs over each other in one white frame"""
        zs = []
        for n in names:
            with Image.open(ROOT/'build/crops'/n) as z:
                z = z.convert('RGB')
                zs.append(z.resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS))
        h = sum(z.height for z in zs)+84+44*(len(zs)-1)
        d.rectangle((L, y, L+width+84, y+h), fill='#bdb6a6')
        d.rectangle((L+4, y+4, L+width+80, y+h-4), fill='white')
        k = y+42
        for z in zs:
            im.paste(z, (L+42, k))
            k += z.height+44
        return y+h

    t(L, 250, 'A public radio station put', 272, 600, serif=True, width=RR-L)
    t(L, 522, '76 Republicans on a list', 272, 600, RUST, serif=True, width=RR-L)
    t(L, 664, 'WITF in Harrisburg, Pennsylvania, carries NPR. This is its rule, and what it asked conservatives two months later.', 72, 450, SEC, width=RR-L)
    d.line((L, 718, RR, 718), fill=INK, width=4)
    t(L, 822, '1  January 28, 2021: a line to add whenever a story quotes one of them', 78, 780, width=RR-L)
    y0, y = 866, frame(['line.png'], 866, 2500)
    x, m = L+2584+80, (y0+y)//2
    t(x, m+70, listed, 420, 700, RUST, serif=True)
    t(x, m+176, 'Republican lawmakers', 64, 600, SEC, width=RR-x)
    y += 88
    t(L, y, 'They had voted against certifying Biden’s win in Pennsylvania, signed a letter against it or joined a lawsuit.', 66, 500, SEC, width=RR-L)
    y += 52
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  March 25, 2021: the same station to conservatives', 78, 780, width=RR-L)
    y = frame(['headline.png', 'trust.png'], y+148, RR-L-84)+48
    d.line((L, y, RR, y), fill=INK, width=4)
    x2, w1 = 1960, 1720
    t(L, y+104, '3  What became of the rule', 78, 780, width=w1)
    t(x2, y+104, '4  Your taxes helped to pay', 78, 780, width=RR-x2)
    k = y+230
    for when, a, b in (('2021', '“any story that quotes a lawmaker”', 'on the list'), ('2023', '“only on stories that are about elections,', 'voting or democracy”'), ('2026', '“mainly” on such stories, and at times', '“as context”. Still on its website.')):
        t(L, k+14, when, 116, 700, RUST, serif=True)
        t(L+330, k-26, a, 66, 550, width=w1-330)
        t(L+330, k+54, b, 66, 550, width=w1-330)
        k += 210
    t(x2, y+316, f'${sum(cash)/1e6:.1f} million', 200, 700, serif=True, width=RR-x2)
    t(x2, y+404, 'from the Corporation for Public Broadcasting', 62, 550, SEC, width=RR-x2)
    k = y+508
    for (a, b), c in zip(years, cash):
        t(x2, k, f'Oct. {a[:4]} to Sept. {b[:4]}', 54, 500, SEC)
        z = round(560*c/max(cash))
        d.rectangle((x2+610, k-46, x2+610+z, k+10), fill=PALE)
        t(x2+610+z+22, k, f'${c:,}', 54, 650)
        k += 78
    y += 812
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('They were listed for an act: a Democrat who did the same would be on the list, too, says the station. In June 2023 it cut the rule back.', SEC),
                   ('The public money was general support for radio and television, most of it for television, not for the list. Nothing here says that the line was false.', SEC),
                   (f'{listed} is the station’s number of June 2023. The cut-outs are from its pages; yellow is ours.', SEC),
                   ('Sources: WITF, pages of Jan. 28 and March 25, 2021, June 20, 2023, and its election page, Dec. 30, 2026; four tax returns of the Corporation.', MUTE)):
        y += 74
        t(L, y, s, 56, 450, col, width=RR-L)
    y += 60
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
