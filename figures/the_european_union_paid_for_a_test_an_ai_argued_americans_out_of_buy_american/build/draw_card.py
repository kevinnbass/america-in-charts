"""Draws CARD.png and three previews: the order to the AI as printed in the study, the grant, the six beliefs and the two results."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#a49d8e'


def table(n, folder='tables'):
    with (ROOT/folder/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def curly(s):
    out, inside = '', False
    for ch in s:
        if ch == '"':
            ch, inside = ('”' if inside else '“'), not inside
        out += '’' if ch == "'" else ch
    return out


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.2, serif=True):
        f, line = font(size, w, serif), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y += size*lh
                line = z
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def crop(name, y):
        """a piece of the printed page at its saved size, the marked words on light rust with a line under them"""
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            g = z.convert('L')
        z = Image.merge('RGB', (g, g, g))
        dz = ImageDraw.Draw(z)
        px = z.load()
        for m in table('marks', 'build/crops'):
            if m['crop'] != name:
                continue
            x1, y1, x2, y2 = (int(m[k]) for k in ('x1', 'y1', 'x2', 'y2'))
            x1, x2 = max(0, x1-8), min(z.width, x2+8)
            for yy in range(y1+4, y2-2):
                for xx in range(x1, x2):
                    v = px[xx, yy][0]
                    px[xx, yy] = (v, v*218//255, v*203//255)
            dz.rectangle((x1, y2-4, x2-1, y2), fill=RUST)
        h = z.height+44
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+(RR-L-z.width)//2, y+22))
        return y+h

    N = {r['what']: r['number'] for r in table('numbers')}
    S = {r['belief']: r for r in table('the_six_beliefs')}
    need(len(S) == 6 and S['Buy American']['number'] == '6', 'the six beliefs')
    t(L, 200, 'The European Union funded', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'an AI test against “Buy American”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 536, f'{int(N["people in the study"]):,} Americans took part, from December 17, 2025, to January 4, 2026. Each of them talked with ChatGPT.', 62, 450, SEC, width=RR-L)
    d.line((L, 584, RR, 584), fill=INK, width=4)
    t(L, 680, '1  The order to the AI, cut out of the study', 72, 780)
    y = crop('order.png', 718)
    y += 196
    z = t(L, y, f'€{int(N["grant"]):,}', 190, 700, RUST, serif=True)
    x = L+z+70
    t(x, y-84, 'of European Union money for the whole project,', 62, 650, width=RR-x)
    t(x, y-6, 'which is about government debt. The study says that this grant funded it.', 62, 450, SEC, width=RR-x)
    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  What the study calls a misconception', 72, 780)
    y = crop('buy_american.png', y+130)
    t(L, y+84, 'Five more were tested. Each person talked about one.', 58, 600, SEC)
    y += 112
    x2, w1 = 1840, 1660
    cells = ['Immigration', 'Trade deficits', 'Tax cuts', 'Rent control', 'Government budgets']
    for k in range(0, 6, 2):
        low = y
        for x, key in zip((L, x2), cells[k:k+2]+([None] if k == 4 else [])):
            if key is None:
                continue
            t(x, y+68, key, 64, 780, RUST)
            s = '“'+curly(S[key]['called a misconception'])+'”'
            low = max(low, para(x, y+142, s, 66, w1 if key != 'Government budgets' else RR-L, 480))
        y = low-20
        if k < 4:
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 8
    y += 16
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '3  How many gave up their belief after three rounds with the AI', 72, 780, width=RR-L)
    y += 128
    x0, full = 1330, 1750
    top = float(N['gave up the belief, no warning'])
    for lab, key, col in ((('People who got no warning',), 'gave up the belief, no warning', RUST),
                          (('People warned strongly that', 'ChatGPT leans to the other party'), 'gave up the belief, strong warning', GRAY)):
        v = float(N[key])
        for i, one in enumerate(lab):
            t(L, y+(76 if len(lab) == 1 else 46+62*i), one, 58, 600, width=x0-L-30)
        d.rectangle((x0, y, x0+round(full*v/top), y+112), fill=col)
        t(x0+round(full*v/top)+30, y+98, f'{v:.0f}%', 124, 700, serif=True)
        y += 136
    y += 14
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('Beliefs of both sides were on the list, and people of both parties were tested. They had been told that they would talk with ChatGPT.', 500, SEC),
                       ('The grant was for a project on government debt. No document I have shows that the EU ordered this test, or what the test cost.', 500, SEC),
                       ('The percentages are for all six beliefs together, not for “Buy American” alone. Two groups with other warnings are on the page.', 500, SEC),
                       ('Sources: DiGiuseppe and Robison, Leiden University, Feb. 20, 2026, pages 1, 4, 8, 13, 14, 29 to 31; European Commission, project 852334.', 450, MUTE)):
        y += 70
        t(L, y, s, 54, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
