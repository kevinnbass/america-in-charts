"""Draws CARD.png and three previews: the ads for a true conservative, who paid for them, and the same giver in Alaska."""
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


def num(s):
    return int(s.strip('$').replace(',', ''))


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

    N = {r['what']: r['count'] for r in table('what_was_counted')}
    G, Q = table('gifts_to_the_two_pacs'), table('quotations')
    v = lambda k: num(N[k])
    mil = lambda x: f'${x/1e6:.2f}'.rstrip('0').rstrip('.')+' million'

    def said(words):
        need(sum(words in q['exact words'] for q in Q) == 1, 'words: '+words)
        return words

    def crop(name, x, y, width, pad=30):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        y = int(y)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+z.height+2*pad-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    def ribbon(x0, a0, a1, x1, b0, b1, c):
        """a band from the edge a0..a1 at x0 to the edge b0..b1 at x1"""
        up, down = [], []
        for i in range(161):
            u = i/160
            m = u*u*(3-2*u)
            up.append((x0+(x1-x0)*u, a0+(b0-a0)*m))
            down.append((x0+(x1-x0)*u, a1+(b1-a1)*m))
        d.polygon(up+down[::-1], fill=c)

    al, ev, st, ot = [v(k) for k in ('raised by Civic Truth Action', 'from Evidence for Impact', 'from the Sixteen Thirty Fund', 'from others')]
    ol, te = v('for Chase Oliver'), v('for Randall Terry')
    need(ev+st+ot == al and ol+te == v('both, by the notices') and N['share of the two liberal groups'] == f'{100*(ev+st)/al:.1f}%', 'the money of 2024')
    t(L, 200, 'The “true conservative” on your YouTube', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'was paid for by the left', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'YouTube ads for Chase Oliver, the Libertarian candidate for president, in the last two weeks before the 2024 election', 62, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)

    t(L, 672, '1  What the ads told young men in swing states', 74, 780)
    y1 = crop('oliver.png', L, 712, 2340)
    t(L, y1+58, 'Washington Free Beacon, Oct. 25, 2024', 46, 450, MUTE)
    x = 2520
    t(x-14, 960, f'{(ev+st)/al:.0%}', 340, 700, RUST, serif=True)
    para(x, 1052, 'of the money for the PAC behind the ads came from liberal groups', 62, RR-x, 550, serif=False, lh=1.2)
    y = max(y1, 1200)+100
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '2  One PAC paid for two very different men', 74, 780)
    t(L, y+176, 'Civic Truth Action, October 2024. The width of a band is its dollars.', 54, 500, SEC)
    top, k, gap = y+300, 640/al, 70
    xa, xb, xc, bar = 1010, 1650, 2190, 46
    pal = {'e': '#e9b9a6', 's': '#dc9a82', 'o': '#dcd6c8'}
    lefts = [('Evidence for Impact', 'a nonprofit', ev, 'e', RUST), ('Sixteen Thirty Fund', '“'+said('dark money hub')+'” of the left', st, 's', RUST), ('Others', '', ot, 'o', '#a39d8f')]
    ya, yb = top, top
    for name, sub, m, c, col in lefts:
        h = m*k
        ribbon(xa+bar, ya, ya+h, xb, yb, yb+h, pal[c])
        d.rectangle((xa, ya, xa+bar, ya+h), fill=col)
        mid = ya+h/2
        if sub:
            t(xa-34, mid-46, name, 62, 650, a='r')
            t(xa-34, mid+36, mil(m), 82, 700, RUST, a='r', serif=True)
            t(xa-34, mid+96, sub, 48, 450, SEC, a='r')
        else:
            t(xa-34, mid+18, f'{name}, ${m:,}', 50, 500, SEC, a='r')
        ya += h+gap
        yb += h
    ybot = yb
    yb, ya = top, top
    for name, sub, m, c, lines in (('Chase Oliver, Libertarian', 'YouTube ads and texts', ol, 's', ('Called a “'+said('true conservative')+'”. He thinks that', 'abortion should be legal nationwide.')),
                                   ('Randall Terry, Constitution Party', 'mail and texts', te, 's', ('Founder of the anti-abortion group Operation Rescue.', 'Flier: “'+said('stop the murder of more than 500,000 unborn babies')+'”'))):
        h = m*k
        ribbon(xb+bar, yb, yb+h, xc, ya, ya+h, pal[c])
        d.rectangle((xc, ya, xc+bar, ya+h), fill=RUST)
        xt = xc+bar+36
        t(xt, ya+54, name, 62, 650, width=RR-xt)
        z = t(xt, ya+142, mil(m), 82, 700, RUST, serif=True)
        t(xt+z+24, ya+142, sub, 50, 500, SEC, width=RR-xt-z-24)
        for i, s in enumerate(lines):
            t(xt, ya+212+60*i, s, 48, 450, SEC, width=RR-xt)
        ya += h+gap+40
        yb += h
    d.rectangle((xb, top, xb+bar, ybot), fill=INK)
    t(xb+bar/2, top-26, 'Civic Truth Action', 58, 700, a='m')
    y = max(ya-60, ybot+70, top+640+2*gap)+40
    d.line((L, y, RR, y), fill=INK, width=4)

    top, xr, wl = y, 1800, 1580
    ff, sp, np = v('Evidence for Impact to Future Forward'), v('of it, to the super PAC'), v('of it, to the nonprofit arm')
    need(ff == sp+np, 'the $48 million')
    t(L, top+100, '3  Its biggest giver also paid Harris’s side', 74, 780, width=wl)
    t(L, top+174, 'Evidence for Impact, July 2024 to June 2025, gave', 54, 500, SEC, width=wl)
    t(L-6, top+350, mil(ff), 170, 700, BLUE, serif=True)
    d.rectangle((L, top+386, L+wl, top+456), fill=BLUE)
    para(L, top+526, 'to Future Forward, the main super PAC for Kamala Harris, and its nonprofit arm', 54, wl, 500, serif=False, lh=1.2)
    t(L-3, top+720, mil(ev), 100, 700, RUST, serif=True)
    d.rectangle((L, top+748, L+round(wl*ev/ff), top+818), fill=RUST)
    t(L+round(wl*ev/ff)+28, top+803, 'to Civic Truth Action, on the same scale', 54, 500)

    al2, li, st2, pr = [v(q) for q in ('raised by Right for Alaska', 'from Liberty Force Action Fund', 'from the Sixteen Thirty Fund, Alaska', 'from a private giver')]
    need(li+st2+pr == al2, 'the money of 2026')
    t(xr, top+100, '4  Two years later, in Alaska', 74, 780, width=RR-xr)
    t(xr, top+174, 'The PAC Right for Alaska backed Gerald Heikes against Republican Dan Sullivan', 54, 500, SEC, width=RR-xr)
    y1 = crop('heikes.png', xr, top+206, RR-xr, 26)
    t(xr, y1+56, 'Reason, Dec. 16, 2026', 46, 450, MUTE)
    yb, x = y1+190, xr
    t(xr, yb-34, 'Who paid Right for Alaska', 54, 650)
    for m, c in ((st2, RUST), (li, '#a39d8f'), (pr, '#cfc8b8')):
        w = (RR-xr)*m/al2
        d.rectangle((round(x), yb, round(x+w)-5, yb+84), fill=c)
        if m != pr:
            t(x+22, yb+60, f'${m:,}', 58, 700, '#ffffff', serif=True)
        x += w
    t(xr, yb+144, 'Sixteen Thirty Fund', 50, 650, RUST)
    t(xr+(RR-xr)*st2/al2, yb+144, 'Liberty Force Action Fund', 50, 550, SEC)
    t(RR, yb+204, f'One private giver, ${pr:,}', 46, 450, MUTE, a='r')
    y = max(top+818, yb+204)+52
    d.line((xr-60, top+30, xr-60, y-30), fill=RULE, width=3)
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, '5  Both times the Sixteen Thirty Fund’s name came out after the vote', 74, 780, width=RR-L)
    cols = (L, 1130, 2060)
    F = [g for g in G if g['giver'] == 'Sixteen Thirty Fund']
    need(len(F) == 4 and all(g['reported'].startswith('after') for g in F), 'after the vote')
    MO = {'08': 'Aug.', '10': 'Oct.'}
    days = lambda p: ' and '.join(f"{MO[g['day'][5:7]]} {int(g['day'][8:])}" for g in F if g['PAC'] == p)
    for i, (yr, p, vote, out) in enumerate((('2024', 'Civic Truth Action', 'Election: Nov. 5', 'Named in the report filed after the election'), ('2026', 'Right for Alaska', 'Primary: Aug. 18', 'Named in the report filed after the primary'))):
        yy = y+194+84*i
        z = t(cols[0], yy, yr, 66, 700, RUST, serif=True)
        dd = days(p).split(' and ')
        t(cols[0]+z+30, yy, f'It gave on {dd[0]} and {dd[1].split()[1]}', 56, 500)
        t(cols[1]+60, yy, vote, 56, 650)
        t(cols[2], yy, out, 56, 500, width=RR-cols[2])
    y += 194+84+48
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Republicans do this to Democrats, too: in 2026 a Republican-aligned PAC paid for five groups that spent nearly $8.3 million in Democratic primaries.', SEC),
                   (f'In Alaska the Sixteen Thirty Fund gave less than half, {st2/al2:.0%}. The Campaign Legal Center calls Liberty Force Action Fund “{said("untraceable")}”.', SEC),
                   ('These were real candidates and legal ads. Whether the Harris campaign was involved in the ads of 2024 is “unclear”, the Free Beacon wrote.', SEC),
                   ('Sources: Federal Election Commission, spending from the PAC’s own estimates; tax return of Evidence for Impact; Wikipedia; Politico, quoted in Reason. Yellow is ours.', MUTE)):
        y += 68
        t(L, y, s, 52, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
