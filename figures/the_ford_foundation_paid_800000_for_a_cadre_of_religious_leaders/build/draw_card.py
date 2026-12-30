"""Draws CARD.png and three previews: a passage cut out of the Ford Foundation's tax return, the four payments, and three more gifts."""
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

    G = {(r['what'], r['year']): r for r in table('quotations')}
    usd = lambda r: int(r['paid'].strip('$').replace(',', ''))
    cad = [G['the cadre', str(y)] for y in range(2022, 2026)]
    total = sum(map(usd, cad))
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    need(total == 800000 and N['of these, on religious leaders'] == N['of these, by the Ford Foundation'] == '6', 'the cadre')

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS)
        im.paste(z, (x, y))
        return y+z.height

    t(L, 214, f'The Ford Foundation paid ${total:,}', 206, 600, serif=True, width=RR-L)
    t(L, 436, 'for a “cadre of religious leaders”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 560, 'The money went to Faith in Public Life, a group in Washington, from 2022 to 2025.', 72, 450, SEC, width=RR-L)
    d.line((L, 616, RR, 616), fill=INK, width=4)
    t(L, 724, '1  What the money was for, cut out of the foundation’s tax return for 2025', 78, 780, width=RR-L)
    y0 = 770
    d.rectangle((L, y0, RR, y0+20), fill='white')
    y = crop('head.png', L+23, y0+20, RR-L-46)
    d.rectangle((L, y, RR, y+30), fill='white')
    y = crop('purpose.png', L+23, y+30, RR-L-46)+16
    white = im.crop((L, y0, RR, y))
    d.rectangle((L, y0, RR, y), fill='#bdb6a6')
    d.rectangle((L+4, y0+4, RR-4, y-4), fill='white')
    im.paste(white.crop((23, 20, RR-L-23, y-y0-16)), (L+23, y0+20))
    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+108, '2  The same sum, four years in a row', 78, 780)
    b, x0, long = y+170, L+210, 1130
    for r in cad:
        t(L, b+74, r['year'], 72, 650, SEC)
        d.rectangle((x0, b+8, x0+round(long*usd(r)/200000), b+88), fill=RUST)
        t(x0+long+30, b+74, r['paid'], 72, 750)
        b += 112
    x2 = 1980
    t(x2, y+366, f'${total:,}', 330, 700, RUST, serif=True, width=RR-x2)
    para(x2, y+506, f'In {int(N["gift lines in the electronic tax returns"].replace(",", ""))/1e6:.1f} million gifts on American tax returns, nobody else wrote “cadre” about religious leaders.', 66, RR-x2, 500, SEC, serif=False, lh=1.27)
    y = b+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+108, '3  The Ford Foundation paid for more than the cadre', 78, 780)
    y += 150
    for key, q, m, who in ((('a new generation', '2016'), 'to develop a new generation of religious leaders committed to this work', 'a new generation of religious leaders', 'Center for American Progress, a think tank on the left. The work was “the domestic debate on reproductive and sexual rights”.'),
                      (('a vocal base', '2020'), 'a campaign to form a stronger vocal base of support for reproductive justice among moderate women of faith', 'a stronger vocal base', 'Faith in Public Life, for Women of Faith 2020'),
                      (('former evangelicals', '2025'), 'to develop a community of former evangelicals who support social justice', 'a community of former evangelicals', 'NEO Philanthropy, for a project called Project 21:12')):
        r = G[key]
        need(q.lower() in r['exact words'].lower(), q)
        t(L, y+84, r['year'], 84, 800)
        t(L, y+182, r['paid'], 84, 800, RUST)
        xq = 720
        z = para(xq, y+80, '“'+q+'”', 84, RR-xq, 480, lh=1.2, mark='“'+m if q.startswith(m) else m)
        t(xq, z-14, who, 52, 500, MUTE, width=RR-xq)
        y = int(max(z+30, y+214))
        if key[1] != '2025':
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    y += 10
    d.line((L, y, RR, y), fill=INK, width=4)
    p = G['the other side', '2021']
    for s, col in (('Many clergy support access to abortion by conviction, and no document here shows that money changed a view.', SEC),
                   ('In 2019 it brought together faith leaders “with a diversity of view points” to develop, too, “a faith based response to restrictions on abortion”.', SEC),
                   ('Givers against abortion pay for work with priests, too: '+p['paid']+' in 2021.', SEC),
                   ('The purpose says what the money was for, not what came of it. The gift of 2016 had a second purpose. Faith in Public Life ended its programs in October 2026.', SEC),
                   ('Sources: tax returns of the Ford Foundation, gifts paid. Not on the card: $350,000 in 2021 for the women’s program, with a wider purpose. The yellow marks are ours.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    y += 60
    need(y <= W*1.2, 'too tall')
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
