"""Draws CARD.png and three previews: the odds of men and women at 46 private colleges, and two cut-outs of Harvard's letter of 1971."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#275a82', '#ffe27a'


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


def figures(r):
    """men and women admitted in percent, and how much more often the one sex got in, all from the original counts"""
    m, w = [int(r[s+' admitted'])/int(r[s+' who applied']) for s in ('men', 'women')]
    v = 100*(max(m, w)/min(m, w)-1)
    return v, f'+{v:.0f}%' if v >= 1 else f'+{v:.1f}%', f'{100*m:.1f} / {100*w:.1f}%'


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28):
        words, f, line = s.split(), font(size, w), []
        for z in words+[None]:
            if z is None or (line and d.textlength(' '.join(line+[z]), font=f) > width):
                d.text((x, y), ' '.join(line), fill=c, font=f, anchor='ls')
                y += size*lh
                line = []
            line.append(z)
        return y

    C = table('the_46_colleges')
    ALL = {r['kind of college']: r for r in table('all_colleges_by_kind')}['private nonprofit, with applicants of both sexes']
    men = [r for r in C if r['who had the better odds'] == 'men']
    women = [r for r in C if r['who had the better odds'] == 'women'][::-1]
    need(len(C) == 46 == len(men)+len(women), 'the 46')

    t(L, 232, 'Title IX still lets private colleges', 236, 600, serif=True, width=RR-L)
    t(L, 462, 'pick undergraduates by sex', 236, 600, INK, serif=True, width=RR-L)
    y = para(L, 618, 'Who had the better odds of getting in, fall 2023: 46 private colleges that admitted fewer than 15 of every 100.', 66, RR-L, 540, SEC, 1.24)
    y = int(y)-20
    d.line((L, y, RR, y), fill=INK, width=4)

    # 1 every college, one bar: how much more often the sex with the better odds got in
    X = ((L, 1710, men, 'Men', BLUE), (1890, RR, women, 'Women', RUST))
    top, step = y+112, 97
    most = max(figures(r)[0] for r in C)
    for x0, x1, rows, who, col in X:
        t(x0, top, f'{who} got in more often at {len(rows)}', 96, 780, col, width=x1-x0)
        t(x0, top+76, 'by this much', 58, 560, SEC)
        t(x1, top+76, 'men / women admitted', 58, 560, SEC, a='r')
        x = x0+540
        k = (x1-420-205-x)/most
        for i, r in enumerate(rows):
            yy = top+176+i*step
            v, more, rates = figures(r)
            star = r['name on the card'] in ('Brown', 'MIT', 'Harvard')
            if star:
                d.rectangle((x0-14, yy-68, x1+14, yy+24), fill=MARK)
            t(x0, yy, r['name on the card'], 72, 780 if star else 560, width=525)
            w = max(1, round(v*k))
            d.rectangle((x, yy-56, x+w-1, yy+8), fill=col)
            t(x+w+16, yy, more, 64, 760, col)
            t(x1, yy, rates, 60, 620 if star else 500, INK if star else SEC, a='r')
    y = top+176+24*step-22

    # 2 the letter
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+108, 'Harvard to Congress, November 1, 1971, against a rule to admit without regard to sex', 84, 780, width=RR-L)
    low = y+150
    for x0, x1, n, M, blank in ((L, 1710, 'letter_longer_run', ((90, 0, 1382, 62), (18, 58, 1382, 120), (18, 118, 1382, 180), (18, 178, 148, 240)), ((150, 182, 1422, 312), (0, 244, 1422, 312))),
                         (1890, RR, 'letter_four_times', ((575, 0, 1395, 62), (34, 60, 1395, 122), (34, 120, 1246, 182)), ((0, 0, 164, 62), (700, 240, 1422, 312), (0, 300, 1422, 312)))):
        with Image.open(ROOT/'build/crops'/(n+'.png')) as z:
            c = Image.new('RGB', (z.width, 312), '#ffffff')
            c.paste(z.convert('RGB'), (0, 0))
        for b in blank:
            c.paste('#ffffff', b)
        m = Image.new('RGB', c.size, '#ffffff')
        g = ImageDraw.Draw(m)
        for b in M:
            g.rectangle(b, fill=MARK)
        c = ImageChops.multiply(c, m).resize((x1-x0, round(c.height*(x1-x0)/c.width)), Image.Resampling.LANCZOS)
        im.paste(c, (x0, low))
        d.rectangle((x0, low, x1, low+c.height), outline='#8d877a', width=3)
    y = low+c.height+66
    d.line((L, y-24, RR, y-24), fill=INK, width=4)
    y = para(L, y+58, f"A gap is no proof that a college prefers one sex: different people apply. Across {int(ALL['colleges']):,} private nonprofits with applicants of both sexes, colleges accepted {float(ALL['women admitted, percent']):.1f}% of applications from women and {float(ALL['men admitted, percent']):.1f}% from men. Harvard gave another reason first: Washington should stay out.", 62, RR-L, 560, INK, 1.24)
    y = para(L, y+6, 'The 46 had at least 1,000 applicants of each sex. Sources: U.S. Department of Education, IPEDS; Congressional Record, page 38639; 20 U.S.C. 1681. The yellow marks are mine, the words around the two sentences are blanked out.', 50, RR-L, 480, MUTE, 1.24)
    return im.crop((0, 0, W, int(y+4)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
