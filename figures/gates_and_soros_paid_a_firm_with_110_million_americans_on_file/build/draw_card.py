"""Draws CARD.png and two previews: four marked cut-outs of the company's slides, and seven payments out of five tax returns."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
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

    M = [r for r in table('money_in_the_tax_returns') if r['state'] == 'paid']
    Q = [r['exact words'] for r in table('quotations')]

    def crop(name, x, y, width, marks=(), boxes=()):
        """a cut-out of a slide, larger; marks are yellow, boxes a rust line around the words (points of the cut-out)"""
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        k = width/z.width
        z = z.resize((round(width), round(z.height*k)), Image.Resampling.LANCZOS)
        pen = Image.new('RGB', z.size, 'white')
        p = ImageDraw.Draw(pen)
        for m in marks:
            p.rectangle([v*k for v in m], fill=MARK)
        z = ImageChops.multiply(z, pen)
        p = ImageDraw.Draw(z)
        for m in boxes:
            p.rounded_rectangle([v*k for v in m], radius=30, outline=RUST, width=12)
        im.paste(z, (round(x), round(y)))
        d.rectangle((x-3, y-3, x+z.width+2, y+z.height+2), outline='#bdb6a6', width=3)
        return y+z.height

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    know = next(q for q in Q if q.startswith('We know the full name')).rstrip('.')
    need('110 million Americans' in Q and 'Our list matches to voter file.' in Q, 'slide 12')
    t(L, 200, 'Gates and Soros paid a firm', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'with 110 million Americans on file', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'Public Democracy tags what moves people to act. Its slides of 2019 were still on its website on Dec. 30, 2026.', 58, 450, SEC, width=RR-L)
    rule(572)
    t(L, 668, '1  The list, cut out of the company’s own slide', 72, 780)
    x2 = 2240
    low = crop('slide12_list', L, 716, 2060, marks=((41, 99, 90, 119), (218, 45, 341, 76), (218, 104, 331, 116)))
    t(x2, 900, '110 million', 250, 600, RUST, serif=True, width=RR-x2)
    t(x2, 1000, 'Americans in one database', 84, 600, INK, serif=True, width=RR-x2)
    y = para(x2, 1138, '“'+know+'”', 94, RR-x2, 500, lh=1.14)
    para(x2, y+34, '“Our list matches to voter file.”', 94, RR-x2, 500, lh=1.18)
    y = low+60
    rule(y)
    t(L, y+98, '2  First a person’s values, then the cause: foreign aid and climate, on three slides', 72, 780, width=RR-L)
    y += 152
    w1, w2 = 1734, 1588
    x2 = RR-w2
    t(L, y+40, 'Four people help hungry children. Each has a reason.', 54, 600, SEC, width=w1)
    t(x2, y+40, 'The next slide: what the same value can lead to', 54, 600, SEC, width=w2)
    low = max(crop('slide08_bible', L, y+76, w1, boxes=((92, 86, 306, 162),)), crop('slide09_foreign_aid', x2, y+76, w2, boxes=((22, 95, 172, 151),)))
    act = next(q for q in Q if q.endswith('act on climate.'))
    top, x2 = low+40, 2180
    low = crop('slide11_climate', L, top, 2020, marks=((4, 8, 344, 40),))
    t(x2, top+44, 'Another slide, about climate', 54, 600, SEC, width=RR-x2)
    need(para(x2, top+130, '“'+act+'”', 72, RR-x2, 500, lh=1.12) < low+72*1.12, 'slide 11 too long')
    y = low+60
    rule(y)
    total = sum(int(r['dollars']) for r in M)
    t(L, y+98, f'3  Who paid, by the tax returns: ${total:,}', 72, 780, width=RR-L)
    y += 130
    WHO = {'Open Society Policy Center': 'Open Society (Soros)', 'Open Society Action Fund': 'Open Society (Soros)', 'Gates Foundation': 'Gates Foundation',
           'Coefficient Giving Action Fund': 'Coefficient Giving Action Fund', 'Good Ventures Foundation': 'Good Ventures (Moskovitz)'}
    christian = next(q for q in Q if 'Christian Middle' in q)
    need('rebuild the infrastructure and advocacy capacity of the "Christian Middle" community' in christian, 'the grant page')
    top = max(int(r['dollars']) for r in M)
    xb, bar, xw = 1330, 530, 2200
    for head, who in (('To the company', 'the company'), ('To its nonprofit arm', 'the nonprofit arm')):
        rows = sorted((r for r in M if r['receiver'] == who), key=lambda r: -int(r['dollars']))
        z = t(L, y+66, head, 62, 780, RUST)
        t(L+z+28, y+66, f"${sum(int(r['dollars']) for r in rows):,}", 62, 780, RUST)
        y += 92
        for r in rows:
            n = int(r['dollars'])
            z = t(L, y+66, WHO[r['payer']], 56, 620)
            t(L+z+22, y+66, r['year'].replace('July 2024 to June 2025', '2024–25'), 48, 450, MUTE)
            d.rectangle((xb, y+20, xb+bar*n/top, y+80), fill=RUST)
            t(xb+bar*n/top+20, y+68, f'${n:,}', 54, 700)
            p = r['purpose in the return'].lower().replace("to support the grantee's work on ", '')
            if n == top:
                p = 'rebuild … the “Christian Middle”'
            t(xw, y+68, '“'+p.replace('“', '‘').replace('”', '’')+'”', 62, 500, serif=True, width=RR-xw)
            y += 96
            d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    y += 26
    rule(y)
    for s, c in (('No grant’s stated purpose names the database. The slides are of 2019, the money is of 2022 to 2025. The company’s founder was trained as a pastor.', SEC),
                 ('Another slide speaks of “tens of millions of Americans” who took action. Dustin Moskovitz is a Facebook co-founder and early investor in Anthropic.', SEC),
                 ('Sources: publicdemocracy.io, marks ours; five IRS returns; for the $750,000, the Gates Foundation’s grant page. Every paper with its address on the page.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
