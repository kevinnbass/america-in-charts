"""Draws CARD.png and three previews: sentences cut out of two pages of a lobby group, its numbers, and its 16 past campaigns."""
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

    Q = {r['what']: r['exact words'] for r in table('quotations')}
    C = table('sixteen_campaigns')
    named = [r for r in C if r['names believers or conservatives as the people reached or taking part'] == 'yes']
    need(len(C) == 16 and len(named) == 12, 'the campaigns')
    need('over 10 Million' in Q['the list'] and 'More than 850K' in Q['opened and signed'] and 'nearly 55K' in Q['opened and signed'], 'the numbers')

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        d.rectangle((L, y, RR, y+z.height+46), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+z.height+43), fill='#ffffff')
        im.paste(z, (L+23, y+23))
        return y+z.height+46

    t(L, 196, 'A lobby group pitched carbon limits', 206, 600, serif=True, width=RR-L)
    t(L, 402, 'to 10 million Christians as “pro-life”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 506, 'Public Democracy Action tells the story on its own website, publicdemocracyaction.org.', 62, 450, SEC, width=RR-L)
    d.line((L, 552, RR, 552), fill=INK, width=4)

    t(L, 648, '1  In the group’s own words: the emails on carbon', 76, 780)
    y = crop('carbon.png', 688)+30
    for x, w, s, c, a in ((L, 1400, '10 million', RUST, 'Evangelicals and Catholics on the list, more than'),
                          (1640, 900, '850,000', INK, 'Opened the emails, more than'),
                          (2690, 810, '55,000', INK, 'Signed the petition, nearly')):
        t(x, y+268, s, 236, 700, c, serif=True, width=w)
        t(x, y+62, a, 54, 550, SEC, width=w)
        if x > L:
            d.line((x-60, y+20, x-60, y+290), fill=RULE, width=4)
    y += 336
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+96, '2  The group did the same for the mercury rule of 2011', 76, 780, width=RR-L)
    y = crop('mercury.png', y+136)
    need('called by 15 House & Senate offices' in Q['the calls from Congress'] and 'Numerous Senate offices' in Q['the Senate offices'], 'the offices')
    t(L, y+78, 'By its account, 15 House and Senate offices asked the partner for a meeting, to “prevent their being targets”.', 58, 600, SEC, width=RR-L)
    t(L, y+154, 'Many Senate offices were grateful for the “support and cover” that the pro-life message gave them.', 58, 600, SEC, width=RR-L)
    y += 196
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+96, '3  Its 16 past campaigns: 12 name believers or conservatives, none liberals or progressives', 76, 780, width=RR-L)
    y += 136
    rows = named+[r for r in C if r not in named]
    for i, r in enumerate(rows):
        x, yy = (L, 1850)[i//8], y+(i % 8)*132
        hit = r in named
        w = r['words that name them'].replace("'", '’')
        t(x, yy+56, r['campaign'].replace("'", '’'), 52, 720, INK if hit else MUTE, width=1650)
        t(x, yy+112, '“'+w+'”' if w else 'names neither side', 50, 480, RUST if hit else MUTE, width=1650)
        if i % 8 < 7:
            d.line((x, yy+131, x+1650, yy+131), fill=RULE, width=3)
    y += 8*132+14
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Mercury does harm unborn children, and an evangelical environmental group was the partner in that campaign.', SEC),
                   ('Every number is the group’s own. Its pages on carbon and mercury carry no date. The group says that it lends “a voice to both sides of the aisle”.', SEC),
                   ('Source: publicdemocracyaction.org, read Dec. 30, 2026. Gray: a poll, a campaign for an evangelical group, and two that name neither side. The marks are ours.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, col, width=RR-L)
    need(y+46 <= 1.2*W, f'too tall: {y+46}')
    return im.crop((0, 0, W, int(y+46)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
