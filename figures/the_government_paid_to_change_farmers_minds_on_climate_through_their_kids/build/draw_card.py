"""Draws CARD.png and three previews: the grant's words cut out of its page, the sum paid, everybody in the plan as a dot, and what the earlier study says."""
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
    M, C = table('money_paid'), {r['what']: r['number'] for r in table('what_was_counted')}
    cents = [round(float(r['paid out in dollars'])*100) for r in M]
    need(cents[0]+cents[1] == cents[2], 'the sum')
    need(sum(round(c/100) for c in cents[:2]) == cents[2]//100, 'the sum in whole dollars')
    years = [r['signed'][:4] for r in M[:2]]

    def said(k, s):
        need(s in Q[k], 'quotation: '+s)
        return '“'+s.replace("'", '’')+'”'

    t(L, 196, 'Farmers doubted climate change.', 190, 600, serif=True)
    t(L, 392, 'The government paid to go through their kids.', 190, 600, RUST, serif=True, width=RR-L)
    t(L, 500, f'Two grants of the U.S. Department of Agriculture for one project, signed in {years[0]} and {years[1]}.', 62, 450, SEC, width=RR-L)
    d.line((L, 546, RR, 546), fill=INK, width=4)
    t(L, 636, '1  The grant’s words, cut out of the government’s page', 66, 780)
    y = crop('farmers.png', L, 672, RR-L)+34
    cw = 2360
    y2 = crop('goal.png', L, y, cw)
    x, w = L+cw+70, RR-L-cw-70
    t(x, y+66, 'Paid for this plan', 62, 600, SEC)
    t(x, y+262, f'${cents[2]//100:,}', 230, 700, RUST, serif=True, width=w)
    for i, who in enumerate(('North Carolina State University', 'Penn State, which took it over')):
        yy = y+400+i*190
        d.line((x, yy-66, RR, yy-66), fill=RULE, width=3)
        t(x, yy+6, f'{years[i]}', 66, 780)
        t(RR, yy+6, f'${round(cents[i]/100):,}', 66, 780, a='r')
        t(x, yy+76, who, 50, 480, SEC, width=w)
    y = y2+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  The plan: teachers teach the kids, the kids reach their parents', 66, 780, width=RR-L)
    n = [int(C[k]) for k in ('Agriculture teachers in the plan', 'Students in the plan, at least', 'Parents in the plan, at least')]
    need(n == [36, 1800, 540], 'the plan')
    rows, p, top = 18, 20, y+240
    xs = (L, 640, 2840)
    for x, k, head in zip(xs, n, ('36 teachers', 'at least 1,800 high school students in agriculture classes', 'at least 540 parents')):
        need(k % rows == 0, 'dots')
        col = INK if x == L else '#8a857a' if x == xs[1] else RUST
        t(x, y+200, head, 56, 700, col if col != '#8a857a' else SEC)
        pitch = p
        for i in range(k):
            a, b = x+i//rows*pitch, top+i % rows*pitch
            d.rounded_rectangle((a, b, a+14, b+14), 5, fill=col)
    for a, b in ((L+2*p+60, 590), (640+100*p+30, 2800)):
        m = top+rows*p//2
        d.line((a, m, b-20, m), fill=INK, width=8)
        d.polygon(((b, m), (b-34, m-24), (b-34, m+24)), fill=INK)
    y = top+rows*p+66
    t(L, y, 'One dot is one person. This was the plan. The grant’s record doesn’t say how it came out.', 50, 480, SEC, width=RR-L)
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '3  The university’s earlier study says why you go through a child', 66, 780, width=RR-L)
    t(L, y+164, f'North Carolina State University, May 2019. {C["Families in the study of 2019"]} families, children 10 to 14 years old, in science class.', 50, 480, SEC, width=RR-L)
    y0 = y+196
    y = crop('study.png', L, y0, cw+140)
    x, w = L+cw+210, RR-L-cw-210
    t(x, y0+104, '+'+C['Points by which parents of the taught children rose more than other parents']+' points', 130, 700, RUST, serif=True, width=w)
    t(x, y0+172, 'more climate concern than other', 50, 480, SEC, width=w)
    t(x, y0+232, 'parents, on a scale of 16', 50, 480, SEC, width=w)
    y += 6
    x2, w1 = 1840, 1660
    R = ((('The parent', 'Politics and gender are', said('identity', 'engrained in personal identity')+' and '+said('identity', 'difficult, if not impossible, to change'), 'impossible, to change”'),
          ('The child', 'Children', said('plasticity', 'still retain a level of plasticity in their opinions'), 'plasticity')),
         (('The daughter', '', said('daughters', 'Daughters seem to be particularly effective'), 'particularly effective”'),
          ('The school', '', said('school', 'The compulsory nature of primary and secondary education')+' is '+said('school', 'an opportunity'), 'compulsory')))
    for row in R:
        low = y
        for x, (head, lead, s, mk) in zip((L, x2), row):
            t(x, y+88, head, 70, 800, RUST)
            low = max(low, para(x, y+168, (lead+' '+s).strip(), 66, w1, mark=mk))
        y = low-46
        if row is R[0]:
            d.line((L, y, RR, y), fill=RULE, width=3)
    y += 24
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('A university wrote the grant’s words. The Department paid for the plan. It’s a small grant, and not every one of these parents farms.', SEC),
                 ('The study is an earlier one on younger children, not on this grant. The parents had agreed to be in it.', SEC),
                 ('Sources: USAspending.gov, grants 2019-67012-29627 and 2019-67012-36586, read on Dec. 30, 2026. Nature Climate Change, May 6, 2019. The marks are ours.', MUTE)):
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
