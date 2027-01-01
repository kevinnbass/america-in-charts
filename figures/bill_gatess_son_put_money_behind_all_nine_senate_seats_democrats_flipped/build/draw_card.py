"""Draws CARD.png and three previews from the tables and two cut-out passages: the nine Senate seats and Rory Gates's gifts."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5600, 100, 3500
PAPER, INK, SEC, MUTE, RUST, GRAY, EDGE, RULE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#b9b2a2', '#bdb6a6', '#e1dcd0'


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
    N = {r['what']: int(r['number']) for r in table('counted')}
    nine = table('nine_senate_seats')
    house = [r for r in table('candidates') if r['chamber'] == 'House' and r['took a seat that a Republican had held'] == 'yes']
    need(len(nine) == 9 and len(house) == N['House seats that a Republican had held, taken by his candidates'], 'the seats')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, right, pad=30):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            k = (right-x-2*pad)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, right, y+h), fill=EDGE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+pad, y+pad))
        return y+h

    size = 230
    lines = ('Bill Gates’s son put money behind', 'all nine Senate seats Democrats flipped')
    while max(d.textlength(s, font=font(size, 600, True)) for s in lines) > RR-L:
        size -= 1
    t(L, 196, lines[0], size, 600, serif=True)
    t(L, 392, lines[1], size, 600, RUST, serif=True)
    t(L, 494, 'Rory Gates’s gifts for the federal elections of 2026, up to October 14, each gift counted once, refunds taken out', 62, 450, SEC, width=RR-L)
    d.line((L, 536, RR, 536), fill=INK, width=4)

    # 1: the nine seats
    t(L, 628, '1  Every Senate seat Democrats took from a Republican, and his gift to the winner', 70, 780)
    xs = (L, 960, 2060, RR)
    y = 706
    for x, s, a in zip(xs, ('State', 'Winner, a Democrat', 'Republican who held the seat', 'His gift'), 'lllr'):
        t(x, y, s, 50, 550, MUTE, a)
    y += 24
    for r in nine:
        d.line((L, y, RR, y), fill=RULE, width=3)
        joint = 'joint fund' in r['given to']
        t(xs[0], y+80, r['state'], 74, 780)
        z = t(xs[1], y+80, r['winner'], 74, 600)
        t(xs[1]+z+24, y+80, r['winner percent'], 52, 500, MUTE)
        z = t(xs[2], y+80, r['Republican who held the seat'], 66, 480, SEC)
        s = f"${int(r['dollars from Rory Gates']):,}"
        z = t(xs[3], y+84, s, 92, 700, RUST, 'r', True)
        if joint:
            t(xs[3]-z-26, y+80, 'joint fund', 48, 500, MUTE, 'r')
        y += 112
    y += 16
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: all the money
    total, hmp, star, cand, rest = [N[k] for k in ('dollars in all', 'dollars to HMP', 'dollars to Lone Star Rising PAC', 'dollars to candidates', 'dollars to all other groups and parties')]
    need(hmp+star+cand+rest == total, 'the sum')
    t(L, y+94, '2  His money up to Oct. 14, 2026', 70, 780)
    t(L, y+320, f'${total:,}', 200, 700, RUST, serif=True, width=1080)
    for i, s in enumerate(('Most of it went to HMP', 'and Lone Star Rising PAC.')):
        t(L, y+420+i*74, s, 60, 500, SEC)
    x0, x1 = 1330, 2560
    yy = y+52
    paxton, against = N['dollars Lone Star Rising PAC spent against Ken Paxton from Sept. 29, 2026 on'], N['dollars HMP spent against Republicans']
    for v, s, u in ((hmp, 'HMP', f'the super PAC for a Democratic House. It spent ${against/1e6:.1f} million against Republicans'),
                    (star, 'Lone Star Rising PAC', f'given Sept. 29. From that day on, ${paxton/1e6:.1f} million in spending against Ken Paxton'),
                    (cand, f"{N['candidates']} candidates", 'one Republican among them: Thomas Massie, $7,000'),
                    (rest, f"{N['all other groups and parties']} other groups", 'party committees, PACs and joint funds')):
        z = t(x0, yy+46, s, 58, 750, width=RR-x0)
        t(x0+z+20, yy+46, u, 50, 500, SEC, width=RR-x0-z-20)
        e = x0+max(8, round((x1-x0)*v/hmp))
        d.rectangle((x0, yy+68, e, yy+122), fill=RUST if v in (hmp, star) else GRAY)
        z = t(e+24, yy+115, f'${v:,}', 56, 780, RUST if v in (hmp, star) else INK)
        if v == cand:
            t(e+24+z+44, yy+115, f"{N['candidates who won']} of them won in November", 56, 700)
        yy += 154
    y = max(yy, y+470)+20
    y = crop('son', L, y, RR)
    t(L, y+62, 'Inside Elections, August 7, 2026. By December the file has $500,000 from him to Way Back PAC.', 50, 500, SEC, width=RR-L)
    y += 98
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3: the House
    t(L, y+94, f'3  He also backed {len(house)} Democrats who took a House seat that a Republican had held', 70, 780, width=RR-L)
    house = sorted((r['seat'], r['who won the seat'].split(' (')[0]) for r in house)
    y += 118
    n = -(-len(house)//4)
    for i, (s, w) in enumerate(house):
        x = L+(i//n)*860
        z = t(x, y+60+(i % n)*76, w, 54, 650)
        t(x+z+16, y+60+(i % n)*76, short(s), 50, 480, MUTE, width=840-z-16)
    y += n*76+34
    d.line((L, y, RR, y), fill=INK, width=4)

    # 4: Texas
    t(L, y+94, '4  Texas: Ken Paxton lost, James Talarico won', 70, 780)
    y = crop('texas', L, y+128, RR)
    t(L, y+62, 'Ballotpedia News, November 6, 2026', 50, 500, SEC)
    y += 98
    d.line((L, y, RR, y), fill=INK, width=4)
    lost = N['candidates who lost in November']+N['candidates not on the November ballot']
    nine_sum = N['dollars behind the nine Senate winners']
    for s, c in ((f'The nine gifts were small, ${nine_sum:,} together. He backed losers, too: {lost} of his {N["candidates"]} candidates didn’t win, Massie among them.', SEC),
                 ('Sources: Federal Election Commission, file of Dec. 20, 2026, and reports of spending; results from Wikipedia, Dec. 30, 2026. The marks are ours.', MUTE)):
        y += 72
        t(L, y, s, 56, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+54)))


SHORT = {'Pennsylvania': 'Pa.', 'North Carolina': 'N.C.', 'South Carolina': 'S.C.', 'New Jersey': 'N.J.', 'New York': 'N.Y.', 'California': 'Calif.', 'Colorado': 'Colo.', 'Michigan': 'Mich.', 'Minnesota': 'Minn.', 'Wisconsin': 'Wis.', 'Nebraska': 'Neb.', 'Montana': 'Mont.', 'Arizona': 'Ariz.'}


def short(s):
    a, b = s.rsplit(' ', 1)
    return SHORT.get(a, a)+' '+b


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
