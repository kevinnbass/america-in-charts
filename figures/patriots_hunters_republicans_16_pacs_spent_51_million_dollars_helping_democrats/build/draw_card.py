"""Draws CARD.png and three previews: 16 PACs with names of the right, the money of the Montana hunters, a text of Principled Patriots, five names of the left."""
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

    P, G, F = table('the_16_pacs'), table('montana_hunters_gifts_by_state'), table('five_names_of_the_left')
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    SP = 'spent for Democrats or against Republicans'
    mil = lambda v: f'${v/1e6:.1f} million'

    def share(r):
        v = 100*num(r['largest giver gave'])/num(r.get('raised') or r['raised, 2021 to 2026'])
        return f'{v:.0f}%' if v >= 1 else f'{v:.1f}%'
    total, big, rest = [num(N[k]) for k in ('dollars the 16 spent that way', 'dollars of the Republican Accountability PAC', 'dollars of the other 15')]
    need(len(P) == 16 and big == num(P[0][SP]) and big+rest == total and round(total/1e6) == 51, 'the sum')

    t(L, 192, 'Patriots, Hunters, Republicans: 16 PACs', 206, 600, serif=True, width=RR-L)
    t(L, 404, 'spent $51 million helping Democrats', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 520, 'Spent for Democrats or against Republicans in the elections of 2022, 2024 and 2026, by PACs with such words in their names', 62, 450, SEC, width=RR-L)
    d.line((L, 570, RR, 570), fill=INK, width=4)

    t(L, 672, f'1  One PAC spent {mil(big)}, the other 15 spent {mil(rest)}', 74, 780)
    x0, x1, full = 1430, 2370, 700
    t(x0, 760, 'Spent', 50, 600, SEC)
    t(x1, 760, 'Largest giver, with its share of all the PAC raised', 50, 600, SEC, width=RR-x1)
    y = 770
    told = {'Montana Hunters and Anglers Leadership Fund': 'a fund manager in New York', 'Principled Patriots PAC': 'Building America, a PAC in Los Angeles', 'Rural Freedom Network': 'its treasurer, a lawyer in Massachusetts'}
    for i, r in enumerate(P):
        y += 84
        v, on = num(r[SP]), r['PAC'] in told
        name = r['PAC']
        size, wt = 60, 700 if on or i == 0 else 500
        while d.textlength(name, font=font(size, wt, True)) > x0-L-30 and size > 44:
            size -= 1
        if on:
            d.rectangle((L-10, y-56, RR+10, y+20), fill='#fbeec0')
        t(L, y, name, size, wt, serif=True)
        w = max(5, round(full*v/big))
        d.rectangle((x0, y-52-6*(i == 0), x0+w, y+10+6*(i == 0)), fill=RUST)
        if i == 0:
            t(x0+28, y-3, mil(v), 58, 700, '#ffffff', serif=True)
        else:
            t(x0+w+22, y, mil(v) if v >= 1e6 else f'${v:,}', 58, 700, RUST, serif=True)
        t(x1+110, y, share(r), 54, 700, a='r')
        t(x1+140, y, told.get(r['PAC'], r['largest giver'].replace("'", '’')), 50, 450, SEC, width=RR-x1-140)
        need(not on or told[r['PAC']] == r['largest giver'], 'the giver')
        d.line((L, y+24, RR, y+24), fill=RULE, width=2)
    y += 60
    d.line((L, y, RR, y), fill=INK, width=4)

    top, xr, wl = y, 1920, 1700
    al = sum(num(g['dollars']) for g in G)
    D = {g['state']: num(g['dollars']) for g in G}
    need(al == num(N['gifts to the Montana hunters for 2024']) and D['New York'] == num(N['from New York']) and D['Montana'] == num(N['from Montana']), 'the hunters')
    t(L, y+100, f"2  Montana Hunters: {round(100*D['New York']/al)}% from New York", 74, 780, width=wl)
    t(L, y+174, 'Montana Hunters and Anglers Leadership Fund, 22 gifts for 2024', 54, 500, SEC, width=wl)
    y += 196
    gx, gf = L+500, 830
    inside = {'New York': N['from the fund manager in New York']+' from one fund manager'}
    for g in G:
        y += 88
        v, hot = num(g['dollars']), g['state'] in ('New York', 'Montana')
        t(L, y, g['state'], 60, 700 if hot else 500, serif=True)
        w = max(5, round(gf*v/D['New York']))
        d.rectangle((gx, y-52, gx+w, y+10), fill=RUST if hot else '#a39d8f')
        if inside.get(g['state']):
            t(gx+24, y-3, inside[g['state']], 50, 600, '#ffffff', width=w-48)
        z = t(gx+w+22, y, f'${v:,}', 60, 700, RUST if hot else SEC, serif=True)
        if g['state'] == 'Washington, D.C.':
            t(gx+w+22+z+24, y, N['from two unions in Washington']+' from two unions', 46, 450, MUTE, width=wl-500-w-z-46)
        if g['state'] == 'Montana':
            t(gx+w+22+z+24, y, 'one giver', 46, 450, MUTE)
    low = y

    y = top
    t(xr, y+100, f"3  Principled Patriots against {N['races of Principled Patriots PAC']} Republicans", 74, 780, width=RR-xr)
    t(xr, y+174, 'It backed Libertarians and other outsiders. Its texts in Michigan:', 54, 500, SEC, width=RR-xr)
    y0, cw = int(y+210), RR-xr
    with Image.open(ROOT/'build/crops/texts.png') as z:
        z = z.convert('RGB')
        z = z.resize((cw-60, round(z.height*(cw-60)/z.width)), Image.Resampling.LANCZOS)
    y1 = y0+z.height+24
    d.rectangle((xr, y0, RR, y1), fill='#bdb6a6')
    d.rectangle((xr+3, y0+3, RR-3, y1-3), fill=z.getpixel((2, 2)))
    im.paste(z, (xr+30, y0+12))
    t(xr, y1+58, 'Washington Free Beacon, Oct. 22, 2026. Christensen is the Libertarian.', 46, 450, MUTE, width=cw)
    pp = next(r for r in P if r['PAC'] == 'Principled Patriots PAC')
    need(pp['share of all it raised'] == '100.0%' and N['races of Principled Patriots PAC'] == '19', 'all from one giver')
    z = t(xr, y1+240, pp['largest giver gave'], 160, 700, RUST, serif=True)
    para(xr+z+36, y1+160, 'every dollar it reported, from Building America, a PAC in Los Angeles', 54, cw-z-36, 500, INK, serif=False)
    t(xr, y1+376, f"In 2024 Building America spent {N['Building America’s spending for Kamala Harris in 2024']} for Kamala Harris.", 54, 500, width=cw)
    y = max(low, y1+376)+56
    d.line((xr-60, top+30, xr-60, y-30), fill=RULE, width=3)
    d.line((L, y, RR, y), fill=INK, width=4)

    raised = num(N['dollars the five raised'])
    need(len(F) == 5 and sum(num(r['raised']) for r in F) == raised, 'the five')
    t(L, y+100, f'4  The right plays this game, too: five PACs with names from the left raised {mil(raised)}', 74, 780, width=RR-L)
    cw = (RR-L)//5
    for i, r in enumerate(F):
        x = L+i*cw
        ye = para(x, y+184, r['PAC'], 58, cw-50, 600, lh=1.1)
        need(ye <= y+184+3*64, 'name of the left')
        v = num(r['raised'])
        t(x, y+340, mil(v) if v >= 1e6 else f'${v:,}', 74, 700, BLUE, serif=True)
        para(x, y+402, share(r)+' from '+r['largest giver'], 46, cw-50, 450, SEC, lh=1.2, serif=False)
    y += 496
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Republicans who oppose Trump started the largest PAC. Veterans, hunters and rural people are in both parties.', SEC),
                   ('The count shows what the PACs did with their money. It doesn’t show that the left paid all 16.', SEC),
                   ('Counted: $10,000 or more on federal candidates, at least 80% of it for Democrats or against Republicans. Principled Patriots: its own estimates.', SEC),
                   ('Sources: Federal Election Commission, bulk files of Dec. 27, 2026; Washington Free Beacon. Yellow is ours.', MUTE)):
        y += 72
        t(L, y, s, 54, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
