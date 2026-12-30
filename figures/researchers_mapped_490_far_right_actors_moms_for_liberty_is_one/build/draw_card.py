"""Draws CARD.png and three previews from the tables and from two cuts out of the report's own pages."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4900, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#d3ccbb', '#f6df8e'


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
    Q = {r['key']: r['exact words'] for r in table('quotations')}
    C = {r['key']: int(r['number']) for r in table('counts')}
    M = {r['key']: int(r['dollars']) for r in table('money')}

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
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

    def quote(key, part=''):
        need(not part or part in Q[key], 'part of '+key)
        return '“'+(part or Q[key]).replace("'", '’')+'”'

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    t(L, 200, f'{C["network"]} names in a “far-right network”.', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'Moms for Liberty is one.', 206, 600, RUST, serif=True)
    t(L, 526, 'University of Southern California and partners, on the fight over California’s schools. On a conference program, April 9, 2026.', 58, 450, SEC, width=RR-L)
    rule(572)

    # 1 the cut
    t(L, 672, '1  Some of the research should not be “published widely”', 78, 780, width=RR-L)
    t(L, 748, 'Footnote 25, cut out of pages 13 and 14 of a report of November 2025 by three professors. Two of them are on the map team.', 50, 550, SEC, width=RR-L)
    parts = []
    for n in ('page13.png', 'page14.png'):
        with Image.open(ROOT/'build/crops'/n) as z:
            z = z.convert('RGB')
            k = (RR-L-46)/z.width
            parts.append(z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS))
    y, h = 784, sum(p.height for p in parts)+56
    d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
    d.rectangle((L+3, y+3, RR-3, y+h-3), fill='white')
    yy = y+26
    for p in parts:
        im.paste(p, (L+23, yy))
        yy += p.height+4
    y += h+64
    rule(y)

    # 2 the map, counted
    t(L, y+98, f'2  From {C["articles"]} news articles to {C["network"]} actors', 78, 780)
    top, cell, cols = y+144, 47, 35
    for i in range(C['network']):
        x0, y0 = L+(i % cols)*cell, top+(i//cols)*cell
        d.rectangle((x0, y0, x0+cell-9, y0+cell-9), fill=RUST if i < C['core'] else PALE)
    bottom = top+((C['network']-1)//cols+1)*cell
    t(L, bottom+48, 'One square is one group or person. The abstract gives the number, not the map.', 46, 500, SEC, width=1650)
    x = 1900
    z = t(x, top+92, str(C['core']), 128, 700, RUST, serif=True)
    t(x+z+30, top+40, '“core far-right actors”', 58, 700, RUST)
    t(x+z+30, top+98, f'found in {C["articles"]} news articles', 50, 500, SEC)
    z = t(x, top+242, str(C['network']), 128, 700, serif=True)
    t(x+z+30, top+190, 'in the “far-right network”', 58, 700)
    t(x+z+30, top+248, 'after a search of the groups’ websites', 50, 500, SEC)
    t(x, top+352, 'The six groups named as central', 50, 700, SEC)
    names = ('Moms for Liberty', 'Heritage Foundation', 'Family Research Council', 'California Policy Center', 'Protect Kids California', 'Californians for Equal Rights Foundation')
    need(all(n in Q['central'] for n in names), 'the six groups')
    for i, n in enumerate(names):
        t(x, top+428+i*66, n, 58, 700 if i == 0 else 480, RUST if i == 0 else INK, width=RR-x)
    y = bottom+176
    rule(y)

    # 3 the report
    t(L, y+98, '3  What the report wants researched, in its own words', 78, 780, width=RR-L)
    y += 150
    x2, w1 = 1900, 1600
    rows = ((('What it is for', 'page 4', quote('purpose', 'how to oppose right-wing extremism')+' and '+quote('purpose', 'buttress progressive litigation and advocacy efforts'), 'progressive litigation'),
             ('Parents and communities', 'page 6', quote('parents', 'what specific aspects of contemporary education create anxiety or opposition'), 'anxiety or opposition”')),
            (('Churches', 'page 5', quote('churches', 'the complex role of churches in sometimes aiding and sometimes resisting right-wing movements'), 'role of churches'),
             ('Students', 'page 13', quote('lessons', 'to counter susceptibility to right-wing extremism and disinformation')+' and '+quote('algorithms', 'help youth reset their algorithms'), 'reset their algorithms”')))
    for row in rows:
        low = y
        for x, (head, page, s, m) in zip((L, x2), row):
            z = t(x, y+70, head, 66, 800, RUST)
            t(x+z+26, y+70, page, 46, 500, MUTE)
            low = max(low, para(x, y+146, s, 66, w1, mark=m))
        y = low-24
        d.line((L, y, RR, y), fill=RULE, width=3)
        y += 12
    z = t(L, y+128, str(C['right_text']), 150, 700, RUST, serif=True)
    t(L+z+30, y+80, 'times “right-wing” in the running text', 58, 650)
    t(L+z+30, y+140, f'pages 4 to 8; {C["right_text"]+C["right_title"]+C["right_boxes"]} with the title and the gray boxes', 46, 500, SEC)
    z = t(x2, y+128, str(C['left_text']), 150, 700, serif=True)
    t(x2+z+30, y+80, 'times “left-wing”', 58, 650)
    t(x2+z+30, y+140, 'none in the title, the boxes or the notes', 46, 500, SEC)
    y += 184
    rule(y)

    # 4 the money
    t(L, y+98, '4  One foundation, one university, two names', 78, 780, width=RR-L)
    y += 128
    for x, head, n, sub, s, m in ((L, 'The foundation’s tax return', M['paid']+M['later'], f'${M["paid"]:,} paid, ${M["later"]:,} still to come', 'The emergence and consequences of far-right movements in education', 'far-right movements'),
                                 (x2, 'The university’s website', M['website'], 'awarded in 2025', Q['website'], 'Culture Wars and Curriculum Conflicts')):
        t(x, y+66, head, 58, 700, SEC)
        t(x, y+216, f'${n:,}', 150, 700, RUST if x == L else INK, serif=True)
        t(x, y+284, sub, 48, 500, SEC, width=w1)
        low = para(x, y+372, '“'+s+'”', 66, w1, mark=m)
    y = low+4
    rule(y)
    for s, col in (('Against it: the report tells researchers to “distinguish” traditional conservatives from “right-wing extremists” (page 5). It is public, and so is its footnote.', SEC),
                   ('No document says that this money paid for the map. That the two sums are one grant is our reading: same giver, university and first words, $3 apart.', SEC),
                   ('Sources: American Educational Research Association, April 9, 2026; National Education Policy Center, Nov. 2025; Spencer Foundation, Form 990-PF to March 31, 2026; USC Rossier.', MUTE)):
        y += 64
        t(L, y, s, 47, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
