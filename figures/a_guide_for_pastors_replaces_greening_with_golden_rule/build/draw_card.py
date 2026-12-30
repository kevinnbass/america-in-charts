"""Draws CARD.png and three previews: the table of words out of the guide for pastors, two of its steps for a sermon, and two numbers."""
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

    Q, G, N = table('quotations'), table('macarthur_grants'), table('whole_set')
    n = {(r['what was counted'].split(',')[0], r['words']): int(r['times']) for r in N}
    need((n['the sample sermon', 'climate change'], len(G)) == (2, 4), 'the counts')
    money = sum(int(r['dollars awarded']) for r in G)
    need(money % 10000 == 0, 'the sum')
    claim = [r['exact words'] for r in Q if r['what'] == "the group's claim"][0]
    churches = claim.split(' to mobilize ')[1].split(' congregations')[0]

    def crop(name, x, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        d.rectangle((x, y, x+z.width+5, y+z.height+5), fill='#bdb6a6')
        im.paste(z, (x+3, y+3))
        return y+z.height+6

    t(L, 192, 'A MacArthur-funded guide keeps climate', 200, 600, serif=True, width=RR-L)
    t(L, 392, 'sermons from sounding left-wing', 200, 600, RUST, serif=True)
    t(L, 492, 'It tells pastors which words to embrace, which to replace, and why. Its own table, page 11, as printed. The marks are ours.', 58, 450, SEC, width=RR-L)
    d.line((L, 534, RR, 534), fill=INK, width=4)
    t(L, 634, 'Out goes “greening”, in comes “Golden Rule”', 96, 780)
    y = crop('table.png', L, 672)

    # below: two of its steps, and the two numbers
    y += 84
    w, gap = 1136, 56
    t(L, y, 'And it has steps for the sermon', 72, 780, width=2*w+gap)
    x2, x3 = L+w+gap, L+2*(w+gap)+30
    t(L, y+76, 'Step 2, beside a Bible verse, page 16', 52, 600, SEC)
    t(x2, y+76, 'Step 4, page 14', 52, 600, SEC)
    z = crop('step2.png', L, y+100)
    facts = [r['exact words'] for r in Q if r['what'] == 'step 4'][0].replace("'", '’')
    first, second = facts.split('—')
    t(x2, y+206, '“'+first+'—', 104, 640, serif=True)
    t(x2, y+322, second+'”', 104, 640, RUST, serif=True, width=w)
    crop('step4.png', x2, z-80)
    top = y-62
    d.line((x3-44, top, x3-44, z), fill=RULE, width=4)
    t(x3, y+52, f'${money/1e6:.2f} million', 160, 700, RUST, serif=True, width=RR-x3)
    t(x3, y+122, 'MacArthur awarded the group behind it,', 50, 550, SEC, width=RR-x3)
    t(x3, y+182, 'in four grants, 2011 to 2017', 50, 550, SEC)
    t(x3, y+366, churches, 160, 700, serif=True)
    t(x3, y+436, 'congregations its church program reaches,', 50, 550, SEC, width=RR-x3)
    t(x3, y+496, 'by the group’s own claim, 2025', 50, 550, SEC)
    y = z+34
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Ministers helped with the guide, and it’s public. It uses “climate change” itself, twice in the sample sermon. No document we read shows how much of MacArthur’s money went into it.', SEC),
                   ('Sources: ecoAmerica, “Let’s Talk Faith & Climate”, 2016; MacArthur Foundation, page on ecoAmerica; ecoAmerica, 2025 impact report. Read on December 30, 2026.', MUTE)):
        y += 62
        t(L, y, s, 48, 450, col, width=RR-L)
    need(y+44 <= 1.2*W, f'too tall: {y+44}')
    return im.crop((0, 0, W, int(y+44)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
