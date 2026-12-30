"""Draws CARD.png and three previews: the grant's words cut out of its page, the four grants, every climate story as a dot, and what the test found."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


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
        long = d.textlength(s, font=font(size, w, serif))
        need((x+long if a == 'l' else x) <= RR+4 and (x if a == 'l' else x-long) >= L, 'over the edge: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return long

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i in range(len(words)):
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

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-46, round(z.height*(width-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+20))
        return y+h

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    M, C = table('the_four_grants'), {r['what']: r['number'] for r in table('what_was_counted')}
    usd = [int(r['dollars awarded']) for r in M]
    need(sum(usd[:4]) == usd[4] == int(C['Dollars awarded, four grants'].replace(',', '')) and round(usd[4]/1e5) == 82, 'the sum')

    def said(k, s):
        need(s in Q[k], 'quotation: '+s)
        return '“'+s.replace("'", '’')+'”'

    t(L, 206, '$8.2 million to put climate change', 206, 600, serif=True, width=RR-L)
    t(L, 418, 'into your weather forecast', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 528, f'Four grants of the National Science Foundation to George Mason University, awarded {M[0]["year"]} to {M[3]["year"]}.', 62, 450, SEC, width=RR-L)
    d.line((L, 574, RR, 574), fill=INK, width=4)
    t(L, 666, '1  The plan for the weathercasters, cut out of the second grant', 66, 780)
    cw, top = 2300, 704
    t(L, top+50, 'For the ones with doubts', 50, 600, SEC)
    y = crop('undecided.png', L, top+76, cw)
    t(L, y+72, 'For the ones who rejected it', 50, 600, SEC)
    y2 = crop('conflict.png', L, y+98, cw)
    x, w = L+cw+70, RR-L-cw-70
    t(x, top+50, 'Awarded', 50, 600, SEC)
    t(x, top+232, f'${usd[4]/1e6:.1f} million', 230, 700, RUST, serif=True, width=w)
    say = ('studies weathercasters', 'plans the national network', 'makes it big', 'takes it to reporters, too')
    step = (y2-(top+300))/4
    for i, r in enumerate(M[:4]):
        yy = top+300+i*step
        need(r['what it does, in our words'].startswith(say[i]), 'what the grant does')
        d.line((x, yy, RR, yy), fill=RULE, width=3)
        t(x, yy+84, r['year'], 62, 780)
        t(RR, yy+84, f'${usd[i]:,}', 62, 780, a='r')
        t(x, yy+150, say[i], 50, 480, SEC, width=w)
    y = y2+8
    x2, w1 = 1840, 1660
    low = y
    for xx, a, b, mk in ((L, 'Why them', said('trust', 'a well-respected source of scientific information in their local communities'), 'well-respected source'),
                         (x2, 'What changed in them', said('views', 'substantial increases in both the science-based views and climate reporting practices'), 'science-based views')):
        z = t(xx, y+92, a, 70, 800, RUST)
        t(xx+z+26, y+92, 'first grant' if xx == L else 'final report, third grant', 50, 480, MUTE)
        low = max(low, para(xx, y+176, b, 66, w1, mark=mk))
    y = low-24
    d.line((L, y, RR, y), fill=INK, width=4)
    n = [int(C[f'Climate stories on the air in {k}'].replace(',', '')) for k in (2014, 2018)]
    t(L, y+92, '2  The weathercasters put it on the air', 66, 780)
    t(L, y+160, 'One dot is one climate story. The count is the university’s, in its final report.', 50, 480, SEC)
    rows, p, y0 = 18, 23, y+300
    x3 = 700
    for xx, k, yr, col in ((L, n[0], 2014, INK), (x3, n[1], 2018, RUST)):
        s = t(xx, y0-32, f'{k:,}', 100, 700, col, serif=True)
        t(xx+s+22, y0-32, f'stories in {yr}' if yr == 2018 else f'in {yr}', 54, 600, SEC)
        for i in range(k):
            a, b = xx+i//rows*p, y0+i % rows*p
            d.rounded_rectangle((a, b, a+16, b+16), 6, fill=col)
    right = x3+(n[1]+rows-1)//rows*p
    d.line((L+4*p+60, y0+rows*p//2, x3-70, y0+rows*p//2), fill=INK, width=8)
    d.polygon(((x3-40, y0+rows*p//2), (x3-74, y0+rows*p//2-24), (x3-74, y0+rows*p//2+24)), fill=INK)
    x4 = right+70
    k = C['Weathercasters in the program at the end of the third grant, August 2019']
    t(x4, y0+76, k, 120, 700, serif=True)
    t(x4, y0+142, 'weathercasters in 2019', 50, 480, SEC, width=RR-x4)
    t(x4, y0+296, C['Share of U.S. media markets with at least one of them'], 120, 700, serif=True)
    t(x4, y0+362, 'of TV markets had one', 50, 480, SEC, width=RR-x4)
    y = y0+rows*p+34
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '3  It depended on liking the person, most of all for conservatives', 66, 780, width=RR-L)
    t(L, y+160, f'The university’s test in South Carolina, published in 2013. {C["People in the test of 2013"]} people. A weathercaster explains a heat wave with global warming.', 50, 480, SEC, width=RR-L)
    y0 = y+192
    y = crop('study.png', L, y0, cw)
    need('No main effect' in Q['no_effect'] and 'more positively were positively influenced' in Q['liked'] and 'less positively were negatively influenced' in Q['liked'], 'the test')
    step = (y-y0)/3
    for i, (a, b, c) in enumerate((('Liked the weathercaster', 'moved toward the message', RUST), ('Didn’t like the weathercaster', 'moved away from it', INK), ('All viewers together', 'no effect on learning', SEC))):
        yy = y0+i*step
        if i:
            d.line((x, yy, RR, yy), fill=RULE, width=3)
        t(x, yy+84, a, 54, 600, SEC, width=w)
        t(x, yy+172, b, 84, 700, c, serif=True, width=w)
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('On all viewers together the test found no effect. The graphics were free, and the plan was for “interested weathercasters”.', SEC),
                 ('The foundation looked into it after four senators complained: no limits on political activity were broken. Awarded isn’t the same as paid out.', SEC),
                 ('Sources: National Science Foundation, awards 0917566, 1043235, 1422431, 1713450; summary of the study; Our Daily Planet, July 24, 2019. The marks are ours.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, c, width=RR-L)
    y = int(y+56)
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, y))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
