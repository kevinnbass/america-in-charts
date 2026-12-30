"""Draws CARD.png and three previews: a block out of a government report on one analyst, that analyst's gifts of 2025 and 2026 with every receiver, and what the two largest receivers spent."""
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

    Q, R, C = [table(n) for n in ('quotations', 'receivers_2025_2026', 'what_was_counted')]
    num = {r['what']: int(r['number']) for r in C}
    usd = lambda v: f'${v:,}'

    def said(words):
        need(any(words in r['exact words'] for r in Q), 'not in the table: '+words)
        return words
    total = num['all gifts, 2025 and 2026']
    dem = num['to Democrats and groups that work for them']
    need(sum(int(r['dollars']) for r in R) == total and sum(int(r['dollars']) for r in R if r['counted as'] == 'Democrats') == dem, 'the sums')

    t(L, 184, 'Bill Gates’s son studied “Right Wing Extremism”', 190, 600, serif=True, width=RR-L)
    t(L, 372, 'and gave Democrats $6.6 million', 190, 600, RUST, serif=True, width=RR-L)
    t(L, 480, 'Rory Gates is an analyst at the Afghanistan War Commission, which Congress created to study 20 years of war.', 64, 450, SEC, width=RR-L)
    y = 524
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 1: the page, and three sums
    said('psychological warfare and brainwashing with a focus on Right Wing Extremism in America since the Civil War.')
    t(L, y+92, 'What the commission printed about him in October 2024', 70, 780)
    with Image.open(ROOT/'build/crops/the_page.png') as c:
        c = c.convert('RGB')
    x1, y1 = L+c.width+60, y+128+c.height+60
    d.rectangle((L, y+128, x1, y1), fill='#bdb6a6')
    d.rectangle((L+3, y+131, x1-3, y1-3), fill='#ffffff')
    im.paste(c, (L+30, y+158))
    t(L, y1+66, 'Efficacy means how well it works.', 58, 550, SEC)
    x = x1+80
    k = y+92
    for v, a, b, col in ((num['to FF PAC on Oct. 18, 2024'], 'that same month, to the super PAC', 'that worked to elect Kamala Harris', INK),
                         (dem, 'for Democrats, from January 2025 on', '', RUST),
                         (num['to Republicans'], 'for one Republican, Thomas Massie', '', INK)):
        big = 200 if v > 10000 else 150
        k += big*.72
        t(x, k, usd(v), big, 700, col, serif=True, width=RR-x)
        k += 80
        t(x, k, a, 60, 550, SEC, width=RR-x)
        if b:
            k += 70
            t(x, k, b, 60, 550, SEC, width=RR-x)
        k += 96
    y = y1+110
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 2: every dollar of 2025 and 2026
    pick = {r['receiver']: int(r['dollars']) for r in R}

    def rest(**want):
        g = [int(r['dollars']) for r in R if all(r[a.replace('_', ' ')] == v for a, v in want.items())]
        return len([v for v in g if v]), sum(g)
    dc, st, jf, ic = rest(kind='candidate', counted_as='Democrats'), rest(kind='state party'), rest(kind='joint fund'), rest(kind='candidate', counted_as='independent')
    small = [n for n in ("THE PAC FOR AMERICA'S FUTURE", 'THE BENCH', 'ZINC COLLECTIVE PAC')]
    need((dc[0], st[0], jf[0], ic[0]) == (68, 6, 3, 5), 'the groups')
    B = [('HMP, the House Majority PAC', pick['HMP'], 1), ('Lone Star Rising PAC', pick['LONE STAR RISING PAC'], 1), ('Way Back PAC', pick['WAY BACK PAC'], 0),
         (f'{dc[0]} Democrats running for Congress', dc[1], 1), ('DCCC, the party’s House campaign', pick['DCCC'], 1), ('DSCC, the party’s Senate campaign', pick['DSCC'], 1),
         ('Project 218', pick['PROJECT 218'], 1), ('DLCC PAC', pick['DLCC PAC'], 1), ('Somos PAC', pick['SOMOS PAC'], 1), ('One for All Committee', pick['ONE FOR ALL COMMITTEE'], 1),
         ('Contest Every Race PAC', pick['CONTEST EVERY RACE PAC'], 1), ('Wheel Dog PAC', pick['WHEEL DOG PAC'], 0), ('Three Democratic victory funds', jf[1], 1), ('Six Democratic state parties', st[1], 1),
         ('Five independents running for Congress', ic[1], 0), ('Three small PACs', sum(pick[n] for n in small), 0), ('Thomas Massie, Republican', num['to Republicans'], 0)]
    need(sum(b[1] for b in B) == total and sum(b[1] for b in B if b[2]) == dem, 'the bars')
    t(L, y+104, f'Where his {usd(total)} went in 2025 and 2026', 84, 780, width=RR-L)
    z = t(L, y+182, 'Red: for Democrats', 56, 700, RUST)
    t(L+z+40, y+182, 'Gray: everybody else', 56, 700, MUTE)
    y += 214
    y0, bx, bw = y, 1400, 880
    for s, v, own in B:
        t(L, y+68, s, 64, 600, width=bx-L-30)
        w = max(6, bw*v/B[0][1])
        d.rectangle((bx, y+12, bx+w, y+82), fill=RUST if own else '#a39c8d')
        if w > 800:
            t(bx+w-24, y+69, usd(v), 64, 700, PAPER, a='r')
        else:
            t(bx+w+20, y+69, usd(v), 64, 650)
        y += 96
    # panel 3: what the two largest receivers spent
    x = 2400
    d.line((x-60, y0-160, x-60, y-6), fill=RULE, width=4)
    t(x, y0-110, 'What the two biggest spend on', 70, 780, width=RR-x)
    k = y0+60
    for name, words, v, a, b in (('HMP', '“Fighting for a Democratic Majority in the House”', num['HMP, spent against Republicans'], 'spent against Republicans in 2026,', 'with money from all its givers'),
                                 ('Lone Star Rising PAC', '', num['Lone Star Rising PAC, spent against Ken Paxton'], 'spent against Ken Paxton in Texas,', 'with money from all its givers')):
        t(x, k, name, 64, 780, RUST)
        if words:
            need(said(words.strip('“”')), words)
            k = para(x, k+92, words, 72, RR-x, 500, lh=1.22, mark='Democratic Majority')+10
            k += 160
        else:
            k += 180
        t(x, k, usd(v), 158, 700, serif=True, width=RR-x)
        t(x, k+84, a, 60, 550, SEC, width=RR-x)
        t(x, k+152, b, 60, 550, SEC, width=RR-x)
        k += 440
    need(k-140 < y, 'panel 3')
    y += 34
    d.line((L, y, RR, y), fill=INK, width=4)
    said('An employee may make a political contribution')
    t(L, y+84, 'The words are the commission’s, about a dissertation. They aren’t an attack on the right.', 62, 700, width=RR-L)
    y += 92
    for s, col in (('He gave to Republicans, too: Massie in 2025, Rand Paul and Todd Young in 2024. Government workers may give to campaigns.', SEC),
                   ('Both parties’ leaders in Congress picked the commission’s members. Way Back and Wheel Dog PAC also back independents, so they’re gray.', SEC),
                   ('Sources: Afghanistan War Commission, Interim Report 2024, page 51; HMP’s home page; Inside Elections, Aug. 7, 2026;', MUTE),
                   ('Federal Election Commission, file of Dec. 20, 2026, each gift counted once, refunds out.', MUTE)):
        y += 68
        t(L, y, s, 52, 450, col, width=RR-L)
    need(y+54 <= 1.2*W, f'too tall: {y+54}')
    return im.crop((0, 0, W, int(y+54)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
