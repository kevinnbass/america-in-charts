"""Draws CARD.png and three previews from the tables and the cut-out passages: the money that went both ways among three groups."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, GRAY, EDGE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#b9b2a2', '#bdb6a6'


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
    N = {r['what']: float(r['number']) for r in table('counted')}
    grants, leaders = table('grants'), table('leaders')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right, scale=None, pad=26, low=0):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            scale = scale or (right-x-2*pad)/z.width
            z = z.resize((round(z.width*scale), round(z.height*scale)), Image.Resampling.LANCZOS)
        need(x+pad+z.width <= right, 'the cut-out is too wide: '+name)
        h = max(z.height+2*pad, low)
        d.rectangle((x, y, right, y+h), fill=EDGE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+pad, y+(h-z.height)//2))
        return y+h

    first = grants[0]
    need(first['name on the card'] == 'Americans for Contraception' and all(int(first['dollars']) > int(r['dollars']) for r in grants[1:]), 'the biggest grant')
    a, b = leaders[:2]
    need(a['president'] == b['president'] and a['executive director'] == b['executive director'] and a['address'] == b['address'], 'the same leaders and address')
    t(L, 200, 'Americans for Family Values’ biggest grant', 196, 600, serif=True, width=RR-L)
    t(L, 406, 'went to Americans for Contraception', 210, 600, RUST, serif=True, width=RR-L)
    t(L, 524, f"${int(first['dollars']):,} in 2025. The two groups have the same president, the same executive director and the same address.", 66, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)

    # 1: the money in both directions; beside it the marked lines of the return
    hub, afc, gnf, her = 'Americans for Family Values', 'Americans for Contraception', 'Good Neighbor Fund', 'Her Campus Media'
    F = {(r['from'], r['to']): int(r['dollars']) for r in table('both_ways')}
    need(F[hub, afc] == int(first['dollars']) == max(F.values()), 'the largest sum')
    t(L, 672, '1  The money went both ways among three groups with one president', 74, 780, width=RR-L)
    post, x0, x1, xn = 780, 820, 1490, 1540

    def arrow(yy, v, out):
        c = RUST if out else BLUE
        t((x0+x1)//2, yy-52, f'${v:,}', 116, 760, c, 'm', width=x1-x0)
        d.line((x0, yy, x1, yy), fill=c, width=8)
        tip, back = (x1, x1-44) if out else (x0, x0+44)
        d.polygon([(tip+(6 if out else -6), yy), (back, yy-24), (back, yy+24)], fill=c)

    rows = ((afc, ('Americans for', 'Contraception'), 'same president, same address', 760), (gnf, ('Good Neighbor', 'Fund'), 'same president', 1230), (her, ('Her Campus', 'Media'), 'a company for college women', 1710))
    for name, two, note, top in rows:
        both = (name, hub) in F
        arrow(top+150, F[hub, name], True)
        if both:
            arrow(top+340, F[name, hub], False)
        mid = top+(172 if both else 72)
        for k, z in enumerate(two):
            t(xn, mid+k*108, z, 106, 600, RUST if name == afc else INK, serif=True, width=2310-xn)
        t(xn, mid+182, note, 52, 500, SEC, width=2310-xn)
    d.line((post, 800, post, 1900), fill=INK, width=6)
    for k, z in enumerate(('Americans', 'for Family', 'Values')):
        t(post-44, 1262+k*136, z, 132, 600, INK, 'r', serif=True, width=post-L-44)

    x2 = 2370
    t(x2, 822, 'The largest grant in its tax return', 54, 600, SEC, width=RR-x2)
    y = crop('grant', x2, 856, RR, None, 26)
    y += 96
    for s, gap in (('Rust: paid by the family values group.', 72), ('Blue: paid to it.', 118),
                   ('The $1,000,000 is from the fund’s return for', 72), ('July 2024 to June 2025. The other four sums', 72), ('are from the returns for 2025.', 118),
                   ('By the same return, the fund also gave the', 72), (f'contraception group ${F[gnf, afc]:,}.', 118),
                   ('The family values return names one more', 72), (f"receiver, {grants[3]['name on the card']}, ${int(grants[3]['dollars']):,}.", 72)):
        t(x2, y, s, 54, 500, RUST if s.startswith('Rust') else BLUE if s.startswith('Blue') else SEC, width=RR-x2)
        y += gap
    y = 2000
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: the same leaders and address
    t(L, y+94, '2  Same president, same executive director, same address', 70, 780, width=RR-L)
    mid, gap = (L+RR)//2, 30
    yy = y+172
    for name, x, right, cap in (('afv', L, mid-gap, 'Tax return of the family values group, 2025'), ('afc', mid+gap, RR, 'Tax return of the contraception group, 2025')):
        t(x, yy, cap, 52, 600, SEC)
        low = crop(name, x, yy+26, right, None, 24)
    y = low+44
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3: where the money came from
    tot, hop, rest, second = [N[k] for k in ('dollars that Americans for Family Values took in', 'dollars of it from the Hopewell Fund', 'dollars of it from everybody else', 'dollars from the Hopewell Fund to Americans for Contraception')]
    t(L, y+94, '3  Most of the family values money came from one fund', 70, 780, width=RR-L)
    yy, cut = y+136, L+round((RR-L)*hop/tot)
    d.rectangle((L, yy, cut, yy+170), fill=BLUE)
    d.rectangle((cut+6, yy, RR, yy+170), fill=GRAY)
    t(L+40, yy+116, f'${hop:,.0f} from the Hopewell Fund', 88, 750, '#ffffff', width=cut-L-80)
    t(cut+40, yy+110, f'${rest:,.0f} from others', 68, 700, INK, width=RR-cut-80)
    t(L, yy+236, f'All ${tot:,.0f} of 2025. The same year Hopewell gave Americans for Contraception ${second:,.0f}.', 56, 500, SEC, width=RR-L)
    y = yy+276
    d.line((L, y, RR, y), fill=INK, width=4)

    # 4: two passages
    t(L, y+94, '4  What it tells creators, and what Carnegie says of its project', 70, 780, width=RR-L)
    yy = y+172
    t(L, yy, 'The group’s page for people who make videos and posts', 52, 600, SEC, width=mid-gap-L)
    t(mid+gap, yy, 'The Carnegie Endowment’s guide, Sept. 9, 2026', 52, 600, SEC, width=RR-mid-gap)
    with Image.open(ROOT/'build/crops/creators.png') as p, Image.open(ROOT/'build/crops/butterfly.png') as q:
        tall = max(round(z.height*(mid-gap-L-68)/z.width) for z in (p, q))+68
    crop('creators', L, yy+26, mid-gap, None, 34, tall)
    y = crop('butterfly', mid+gap, yy+26, RR, None, 34, tall)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The tax returns are public, and gifts among groups with one president are legal. The returns don’t say why money went both ways.', SEC),
                 ('The family values group named itself as the sponsor of a TV segment. Its website says that it’s there for “all families”.', SEC),
                 ('Her Campus calls the Butterfly Collective its own. The return doesn’t tie the $250,000 to it.', SEC),
                 ('Sources: tax returns in the IRS archive; americansforfamilyvalues.org/partners, Dec. 30, 2026; Carnegie Endowment. The marks are ours.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
