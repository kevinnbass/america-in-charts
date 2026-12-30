"""Draws CARD.png and three previews: the leader's sentence and the plan cut out of their pages, the sums, and who carries the message in four studies."""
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
    M = {r['key']: r for r in table('the_four_studies')}
    usd = {k: float(r['dollars awarded']) for k, r in M.items() if r['dollars awarded'][0] != 'n'}
    need(set(usd) == {'clubs', 'shops', 'michigan', 'sum'} and round(sum(v for k, v in usd.items() if k != 'sum'), 2) == usd['sum'], 'the sum')
    need(f"{usd['clubs']/1e6:.1f} {usd['sum']/1e6:.1f}" == '1.9 4.4', 'the rounded sums')

    def said(k, s):
        need(s in Q[k], 'quotation: '+s)
        return '“'+s.replace("'", '’')+'”'

    t(L, 200, '$1.9 million to change gun safety', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'attitudes in 50 4-H shooting clubs', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 524, 'Awarded to Brown University by the Centers for Disease Control, starting in 2020. For adults and youth in the clubs.', 62, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 664, '1  Why the kids, in the words of the doctor who led the study', 66, 780)
    y = crop('ama.png', L, 704, RR-L)
    t(L, y+62, 'American Medical Association, interview, October 29, 2020', 50, 480, MUTE)
    y += 100
    cw, x = 2300, L+2300+70
    w = RR-x
    t(L, y+56, 'What the study was to do, cut out of the plan', 54, 600, SEC)
    y0 = y+84
    y = crop('plan.png', L, y0, cw)
    t(x, y0+44, 'Awarded', 54, 600, SEC)
    t(x, y0+212, f"${usd['clubs']/1e6:.1f} million", 230, 700, RUST, serif=True, width=w)
    t(x, y0+314, '4-H’s network reaches', 54, 600, SEC, width=w)
    need('reaches nearly 6 million youth' in Q['scaled'], 'the reach')
    t(x, y0+418, 'nearly 6 million youth', 104, 700, serif=True, width=w)
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '2  Four studies on guns. Look at who carries the message.', 72, 780, width=RR-L)
    y += 130
    x1, sx = 1110, 2990
    qw = sx-x1-70
    ROWS = (('clubs', 'The kids’ club', ('Centers for Disease Control', 'Brown University'), said('trusted', 'trusted messenger for firearm safety'), '“trusted messenger', '4-H’s shooting program, in the plan'),
            ('shops', 'The gun shop', ('Centers for Disease Control', 'University of Colorado'), said('itself', 'intentional messaging from the firearms community itself'), 'from the firearms community itself”', 'on suicide prevention, in the plan'),
            ('veterans', 'Another veteran', ('Department of Veterans Affairs',), None, '', 'What can get in the way, by the plan’s own list'),
            ('michigan', 'A tested message', ('National Institutes of Health', 'University of Michigan'), said('outreach', 'public awareness campaigns and tailored outreach to high-risk groups'), 'tailored outreach', 'to help carry out Michigan’s new gun laws, in the plan'))
    for i, (k, head, who, s, m, note) in enumerate(ROWS):
        need(who[0] == M[k]['who awarded it'] and (len(who) == 1 or who[1] == M[k]['who got it']), 'who awarded it')
        if i:
            d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+108, head, 118, 700, RUST, serif=True, width=x1-L-50)
        yy = y+188
        for z in who:
            t(L, yy, z, 48, 480, SEC, width=x1-L-50)
            yy += 60
        if s:
            low = para(x1, y+96, s, 69, qw, mark=m)
            t(x1, low, note, 48, 480, MUTE, width=qw)
            low += 30
        else:
            t(x1, y+72, note, 48, 480, MUTE, width=qw)
            low = crop('veiled.png', x1, y+94, qw)+10
        if k in usd:
            t(RR, y+108, f'${usd[k]:,.0f}', 100, 700, a='r', serif=True, width=RR-sx)
        else:
            need(M[k]['dollars awarded'] == 'none printed', 'no sum')
            t(RR, y+100, 'no sum in the record', 48, 480, MUTE, a='r')
        y = max(low, yy-30)+14
    d.line((L, y, RR, y), fill=RULE, width=3)
    z = t(RR, y+106, f"${usd['sum']/1e6:.1f} million", 118, 700, RUST, a='r', serif=True)
    t(RR-z-40, y+100, 'The three with a sum, together', 58, 600, SEC, a='r')
    y += 146
    d.line((L, y, RR, y), fill=INK, width=4)
    need('temporary removal' in Q['storage'] and 'temporarily reducing access' in Q['partnership'] and 'representative of Michigan residents' in Q['residents'], 'the foot')
    for s, c in (('All four studies want fewer deaths, many of them suicides. In the 4-H plan the attitudes are about “firearm injury prevention”, and 4-H is a partner.', SEC),
                 ('The gun shops take part themselves. The Michigan test was for all residents, not only gun owners. Four separate studies. Awarded isn’t the same as paid out.', SEC),
                 ('Sources: NIH project database 10163492, 10163032, 10369508, 10811214; USAspending; American Medical Association. Reading them together is ours, and so are the marks.', MUTE)):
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
