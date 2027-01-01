"""Draws CARD.png and three previews: a group in Idaho in its own words, its biggest donor, the 13 Republicans it spent money against, and whom its donor pays and is paid by."""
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

    Q, R, G, F = [table(n) for n in ('quotations', 'the_13_candidates', 'who_the_pac_gave_to', 'western_futures_to_the_pac')]

    def said(words):
        need(any(words in r['exact words'] for r in Q), 'not in the table: '+words)
        return words
    usd = lambda v: f'${v:,}'
    total = sum(int(r['dollars spent against']) for r in R)
    lost = [r['result'] for r in R].count('lost')
    dem, ind = [sum(r['party'] == p for r in G) for p in ('Democrat', 'independent')]
    fund = sum(int(r['dollars']) for r in F)
    late = sum(int(r['dollars']) for r in F if r['before the primary of May 19, 2026'] == 'no' and r['kind'] == 'money')
    need((total, len(R), lost, dem, ind, len(G), fund, late) == (482554, 13, 7, 15, 5, 20, 2700000, 1500000), 'the numbers')

    t(L, 206, 'A PAC that backs Democrats funded', 208, 600, serif=True, width=RR-L)
    t(L, 416, 'the fight against Idaho’s conservatives', 208, 600, RUST, serif=True, width=RR-L)
    t(L, 524, 'The fight was in the Republican primary for the state legislature on May 19, 2026.', 64, 450, SEC, width=RR-L)
    d.line((L, 570, RR, 570), fill=INK, width=4)

    # panel 1: the group in its own words, and the check
    y = 570
    t(L, y+94, 'What the group says it does', 72, 780)
    with Image.open(ROOT/'build/crops/the_group.png') as c:
        c = c.convert('RGB')
    x1, y1 = L+c.width+46, y+130+c.height+36
    d.rectangle((L, y+130, x1, y1), fill='#bdb6a6')
    d.rectangle((L+3, y+133, x1-3, y1-3), fill='#ffffff')
    im.paste(c, (L+23, y+146))
    x = x1+90
    t(x, y+94, 'Its biggest donor', 72, 780, width=RR-x)
    said('largest donation comes from Way Back PAC')
    z = said('$350,000')
    t(x, y+390, z, 268, 700, RUST, serif=True, width=RR-x)
    t(x, y+516, 'from Way Back PAC in Wyoming,', 66, 550, SEC, width=RR-x)
    t(x, y+604, 'the PAC that backs Democrats,', 66, 550, SEC, width=RR-x)
    t(x, y+692, 'before the primary of May 19', 66, 550, SEC, width=RR-x)
    y = y1+48
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 2: all 13
    t(L, y+108, f'The group spent {usd(total)} against 13 Republicans. Seven lost.', 92, 780, width=RR-L)
    y += 150
    bx, bw, top = 1560, 1290, max(int(r['dollars spent against']) for r in R)
    for r in R:
        v, gone = int(r['dollars spent against']), r['result'] == 'lost'
        c = RUST if gone else INK
        z = t(L, y+66, r['candidate'], 66, 720, c)
        t(bx-40, y+66, r['seat'].split(', seat')[0], 50, 450, MUTE, a='r', width=bx-40-L-z-30)
        w = bw*v/top
        d.rectangle((bx, y+14, bx+w, y+80), fill=RUST if gone else '#b9b2a2')
        t(bx+w+24, y+66, usd(v), 60, 650)
        t(RR, y+66, r['result'], 66, 780 if gone else 500, RUST if gone else SEC, a='r')
        y += 92
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)

    # panel 3: whom the PAC gave to, who gave to the PAC
    cut = 2300
    t(L, y+98, 'The PAC’s checks to candidates for Congress:', 76, 780)
    t(L, y+186, f'{dem} Democrats, {ind} independents, no Republican', 76, 780)
    t(L, y+262, 'All 20 in its reports to November 23, 2026. Democrats in blue. One ran in Idaho.', 52, 500, SEC, width=cut-L-60)
    cols, yy = (L, L+1095), y+290
    for i, r in enumerate(G):
        x, k = cols[i//10], yy+(i % 10)*64
        own = r['party'] == 'Democrat'
        z = t(x, k+56, r['candidate'], 50, 680, BLUE if own else RUST if r['state'] == 'Idaho' else INK)
        z += t(x+z+16, k+56, r['state']+('' if own else ', ind.'), 48, 450, SEC)+16
        t(x+1040, k+56, usd(int(r['dollars'])), 50, 550, a='r')
        need(z < 875, 'name '+r['candidate'])
    d.line((cut, y+44, cut, yy+10*64), fill=RULE, width=4)
    x = cut+70
    t(x, y+98, 'The PAC’s biggest giver', 76, 780, width=RR-x)
    t(x, y+258, usd(fund), 150, 700, serif=True, width=RR-x)
    t(x, y+340, 'from Western Futures Fund in Wyoming,', 56, 550, SEC, width=RR-x)
    t(x, y+410, 'which doesn’t name its donors', 56, 550, SEC, width=RR-x)
    said('WESTERN FUTURES FUND INC')
    said('2750000')
    said('on the American left')
    d.line((x, y+460, RR, y+460), fill=RULE, width=4)
    t(x, y+548, 'One giver reported it anyway', 60, 780, width=RR-x)
    t(x, y+706, usd(2750000), 150, 700, serif=True, width=RR-x)
    t(x, y+788, 'given to that fund in 2024 by the Sixteen', 56, 550, SEC, width=RR-x)
    t(x, y+858, 'Thirty Fund, a big money fund of the left', 56, 550, SEC, width=RR-x)
    y = max(yy+10*64, y+870)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    said('45% of the PAC')
    said('$511,040')
    said('$506,757')
    said('unsuccessful in ousting its three biggest targets')
    said('incumbents focused on culture war issues')
    t(L, y+82, 'Groups from other states spent money for the conservatives, too, and 45% of this group’s money came from Idaho.', 60, 700, width=RR-L)
    y += 88
    for s, col in (('Make Liberty Win of Virginia spent $511,040. The Citizens Alliance of Idaho, funded almost entirely from outside Idaho, spent $506,757.', SEC),
                   ('No document shows that one of these gifts paid for the next. $1.5 million of the $2.7 million came in July and October, after the primary.', SEC),
                   ('“Conservatives” is our word. Idaho Education News calls the 13 “mostly incumbents focused on culture war issues”.', SEC),
                   ('Sources: the group’s home page; Idaho Education News, May 18 and June 16, 2026; State of Idaho, canvass; Federal Election Commission, C00824342; tax return of Sixteen Thirty Fund.', MUTE)):
        y += 64
        t(L, y, s, 50, 450, col, width=RR-L)
    need(y+50 <= 1.2*W, f'too tall: {y+50}')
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
