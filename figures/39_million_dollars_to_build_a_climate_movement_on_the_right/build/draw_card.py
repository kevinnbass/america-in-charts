"""Draws CARD.png and three previews: the donor's own words, one square for each grant of DEPLOY/US, the money in and the money on."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#bdb6a6', '#f6df8e'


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
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((RR-L-46, round(z.height*(RR-L-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((L, y, RR, y+h), fill=PALE)
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (L+23, y+22))
        return y+h

    G, Y, M, R, Q = [table(n) for n in ('all_102_grants_of_deploy_us', 'grants_with_climate_in_the_purpose', 'founders_pledge_to_deploy_us', 'who_got_the_grants_2024_and_2025', 'quotations')]
    words = {r['exact words'] for r in Q}

    t(L, 200, '$39.9 million to build', 206, 600, serif=True)
    t(L, 412, 'a climate movement on the right', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 520, 'That is what Founders Pledge, a donor group, says it has given DEPLOY/US, which hands much of it on to groups on the right.', 58, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)
    t(L, 662, '1  The plan, cut out of the page for donors', 72, 780)
    t(RR, 662, '“Ecoright” is their word for climate groups on the right', 54, 480, SEC, 'r')
    y = crop('plan.png', 704)
    y = crop('states.png', y+26)
    y += 56
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '2  Then the word “climate” disappeared', 72, 780)
    t(L, y+176, 'One square is one grant of DEPLOY/US. It is filled if the purpose in the tax return has the word “climate”.', 54, 480, SEC, width=RR-L)
    y += 222
    sq, st, x0 = 66, 78, 290
    first, rows = y, []
    for r in Y:
        n, k = int(r['grants']), int(r['climate in the purpose'])
        mine = [g for g in G if g['year'] == r['year']]
        need(len(mine) == n and sum('climate' in g['purpose'].lower() for g in mine) == k, 'the grants of '+r['year'])
        t(L, y+54, r['year'], 58, 700)
        for i in range(n):
            q = (x0+i*st, y, x0+i*st+sq, y+sq)
            if i < k:
                d.rectangle(q, fill=RUST)
            else:
                d.rectangle(q, fill='#ffffff', outline=MUTE, width=4)
        rows.append((y, n, k))
        y += 88
        if r['year'] == '2023':
            y += 34
    for a, b, c in ((0, 4, RUST), (4, 6, INK)):
        n, k = sum(r[1] for r in rows[a:b]), sum(r[2] for r in rows[a:b])
        mid = (rows[a][0]+rows[b-1][0]+sq)//2
        t(RR, mid+44, f'{k} of {n}', 164, 700, c, 'r', serif=True)
    y += 20
    for yr, s, m in (('2023', "TO SUPPORT THE ORG'S EDUCATIONAL EFFORTS RELATED TO CLIMATE-CHANGE MITIGATION", 'CLIMATE-CHANGE MITIGATION'),
                     ('2025', "TO SUPPORT THE ORG'S EFFORTS RELATED TO CLEAN ENERGY AND POLLUTION MITIGATION", 'CLEAN ENERGY AND POLLUTION MITIGATION')):
        need(s in words and s.endswith(m), 'purpose')
        need(max({g['purpose'] for g in G if g['year'] == yr}, key=[g['purpose'] for g in G if g['year'] == yr].count) == s, 'most used purpose of '+yr)
        y += 84
        z = t(L, y, 'Most of '+yr+':', 54, 700)
        f, x = font(60, 500, True), L+430
        need(z < 420, 'label')
        s = '“'+s.replace("'", '’')+'”'
        k = d.textlength(s[:s.index(m)], font=f)
        d.rectangle((x+k-8, y-54, x+k+d.textlength(m, font=f)+8, y+16), fill=MARK)
        need(t(x, y, s, 60, 500, serif=True) < RR-x, 'purpose too wide')
    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '3  The money comes in', 72, 780)
    x2 = 1590
    t(x2, y+98, 'Who got money from DEPLOY/US', 72, 780)
    t(L, y+172, 'Founders Pledge to DEPLOY/US', 54, 480, SEC)
    t(x2, y+172, 'All that got over $1 million, 2024 and 2025 together', 54, 480, SEC, width=RR-x2)
    y += 210
    top = max(int(r['dollars']) for r in M)
    scale = 1290/top
    big = [r for r in R if int(r['dollars together']) > 1_000_000]
    step = 82
    for i, r in enumerate(M):
        v, q = int(r['dollars']), y+i*(step*len(big)//3)
        t(L, q+66, r['year'], 58, 700)
        t(L, q+190, f'${v:,}', 132, 700, RUST, serif=True)
        d.rectangle((L, q+226, L+round(v*scale), q+276), fill=RUST)
    for i, r in enumerate(big):
        v, q = int(r['dollars together']), y+i*step
        on = r['recipient'] in ('Evangelical Environmental Network', 'American Conservation Coalition')
        z = t(x2, q+58, r['recipient'], 52, 760 if on else 500, RUST if on else INK, width=1300)
        if on:
            who = {'E': 'Christians', 'A': 'young conservatives'}[r['recipient'][0]]
            need(z+24+t(x2+z+24, q+58, who, 46, 500, RUST) < 1330, 'no room')
        need(d.textlength(r['recipient'], font=font(52, 760 if on else 500)) < 1300, 'long name')
        d.rectangle((2990-60, q+20, 2990-60+round(v*scale), q+62), fill=RUST if on else PALE)
        t(RR, q+58, f'${v:,}', 52, 760 if on else 600, RUST if on else INK, 'r')
        if i:
            d.line((x2, q-2, RR, q-2), fill=RULE, width=2)
    y += step*len(big)+36
    d.line((L, y, RR, y), fill=INK, width=4)
    three = sum(int(r['dollars']) for r in M)/1e6
    for s, col in (('Against it: these are real conservatives, and some of the groups are older than the money. Groups on the left get about ten times as much, says Founders Pledge.', SEC),
                   ('All of it is public. The tax returns don’t say why the word went. The sentence on conservative media is Founders Pledge’s, not DEPLOY/US’s.', SEC),
                   (f'The three years make ${three:.1f} million by US tax returns. $39.9 million is Founders Pledge’s own count, read in December 2026. Not every group listed is on the right.', SEC),
                   ('Sources: Founders Pledge, page on DEPLOY/US, June 6, 2024; tax returns of Founders Pledge, Inc. and DEPLOY/US. Every grant is on the page.', MUTE)):
        y += 68
        t(L, y, s, 45, 450, col)
        need(d.textlength(s, font=font(45, 450)) <= RR-L, 'foot too wide')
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
