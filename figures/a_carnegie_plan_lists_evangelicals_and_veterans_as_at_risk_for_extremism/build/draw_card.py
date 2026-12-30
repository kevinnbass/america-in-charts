"""Draws CARD.png and three previews: one task out of a Carnegie report, its tactics for the right and the left, and a line on Republicans."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#f6dcd2'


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
    Q = {r['what']: r['exact words'] for r in table('quotations')}
    T = table('tactics_page_16')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=RR-L):
        need(size >= 40 and d.textlength(s, font=font(size, w, serif)) <= width, 'too wide or too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')

    def para(x, y, s, size, width, w=450, c=INK, lh=1.2, serif=True, back=None):
        f, lines = font(size, w, serif), ['']
        for z in s.split():
            if lines[-1] and d.textlength(lines[-1]+' '+z, font=f) > width:
                lines.append('')
            lines[-1] = (lines[-1]+' '+z).strip()
        for s in lines:
            if back:
                d.rectangle((x-10, y-size*.86, x+d.textlength(s, font=f)+10, y+size*.3), fill=back)
            d.text((x, y), s, fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (RR-L-80)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+64
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+40, y+32))
        return y+h

    t(L, 214, 'A Carnegie plan lists evangelicals', 214, 600, serif=True)
    t(L, 432, 'and veterans as “at-risk” for extremism', 194, 600, RUST, serif=True)
    t(L, 540, 'From “Five Strategies to Support U.S. Democracy”, Carnegie Endowment, September 2022.', 66, 450, SEC)
    d.line((L, 588, RR, 588), fill=INK, width=4)
    t(L, 690, '1  One of the plan’s tasks, cut out of page 22', 78, 780)
    y = crop('page22.png', 730)
    t(L, y+76, '“Supportive of violence” describes the last of the three groups.', 58, 500, SEC)
    y += 126
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  For the left: “engage”. For the right: “counter-extremism”.', 78, 780)
    y += 214
    x2, w1 = 1850, 1600
    top, low = y, y
    for x, side, key, col in ((L, 'the left', 'for the left', BLUE), (x2, 'the right', 'for the right', RUST)):
        t(x, top, 'For '+side, 72, 800, col)
        z = para(x, top+112, '“'+Q[key]+'”', 88, w1, 600, col, 1.15)
        low = max(low, z)
    y = low-20
    lows = []
    for x, side in ((L, 'the left'), (x2, 'the right')):
        z = y+40
        t(x, z, 'Its own tactics in the plan’s table, page 16', 50, 600, MUTE)
        z += 86
        for r in [r for r in T if r['strategy for'] == side]:
            hot = r['tactic, exact words'].startswith('Counter-extremism')
            z = para(x, z, r['tactic, exact words'], 66, w1, 620 if hot else 480, RUST if hot else INK, back=PALE if hot else None)+22
        lows.append(z)
    d.line((x2-75, top-60, x2-75, max(lows)-80), fill=RULE, width=4)
    y = max(lows)-4
    both = [r for r in T if r['strategy for'] == 'both']
    need(len(T) == 9 and len(both) == 3, 'nine tactics')
    t(L, y+30, 'Three more are for both: mass information campaigns, “a positive vision of masculinity”, and jobs with high wages.', 58, 500, SEC)
    y += 84
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '3  And for Republicans, a new identity, page 19', 78, 780)
    y = crop('page19.png', int(y+144))+44
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 6
    for s, c in (('Against it: Carnegie says that the views are the author’s and may not be its own. The plan criticizes the left, too,', SEC),
                 ('and says that far-left violence is rising. Its first strategy: “enable responsible conservatives to vote for democracy”.', SEC),
                 ('The table on page 16 names no evangelicals and no veterans. Page 22 does. Reading the two together is ours.', SEC),
                 ('Source: the report, 80 pages, carnegieendowment.org. It thanks the Hewlett and Klarman Family Foundations for support. The marks are ours.', MUTE)):
        y += 74
        t(L, y, s, 56 if c == SEC else 48, 450, c)
    need('enable responsible conservatives to vote for democracy' == Q['for conservatives'], 'first strategy')
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
