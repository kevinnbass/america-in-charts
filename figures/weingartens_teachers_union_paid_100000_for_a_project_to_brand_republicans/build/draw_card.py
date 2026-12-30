"""Draws CARD.png and three previews: the union's form for the IRS, page 24 of the slides, and what the messages changed."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14'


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.16, serif=True):
        f, line = font(size, w, serif), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                line, y = '', y+size*lh
            line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def crop(name, x, y, pad=20):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        if pad:
            d.rectangle((x, y, x+z.width+2*pad, y+z.height+2*pad), fill='#ffffff', outline='#bdb6a6', width=3)
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    Q = [r['exact words'] for r in table('quotations')]
    V, N = table('would_you_vote_for_a_maga_republican'), table('what_was_counted')

    def said(s):
        need(s in Q, 'not in the table of quotations: '+s)
        return '“'+s+'”'

    need([int(r['number']) for r in N] == [7889199, 103, 48, 54, 1, 7506278, 6437521], 'the counts')
    t(L, 196, 'Weingarten’s teachers’ union paid $100,000', 190, 600, serif=True, width=RR-L)
    t(L, 386, 'for a project to brand Republicans', 190, 600, RUST, serif=True, width=RR-L)
    t(L, 492, 'October 5, 2022, a month before the midterm election. To the Center for American Progress Action Fund, a progressive group.', 58, 450, SEC, width=RR-L)
    d.line((L, 536, RR, 536), fill=INK, width=4)
    t(L, 632, '1  What the union’s political fund told the IRS', 72, 780)
    y = crop('form_name', L, 670)
    y = crop('form_payment', L, y+14)
    t(L, y+72, f'Such funds have reported {int(N[0]["number"])/1e6:.1f} million payments since 2001. This is the only one that names a side to be branded.', 56, 550, SEC, width=RR-L)
    y += 116
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+96, '2  The slides, to “sharpen the brand of the Republican Party”', 72, 780)
    top = y+136
    low = crop('slide24', L, top, 0)
    x, w = L+2240+70, RR-L-2240-70
    t(x, top+44, 'The project’s slides, April 25, 2022. Left: page 24.', 50, 600, SEC, width=w)
    z = top+150
    for page, words in (('Page 7', 'Democrats have no Consistent Branding of GOP'), ('Page 8', 'Republicans have much better followers')):
        t(x, z, page, 50, 700, RUST)
        z = para(x, z+88, said(words), 84, w, 500)+30
    d.line((x, z-50, RR, z-50), fill=RULE, width=4)
    t(x, z+30, 'Nine days later, Joe Biden', 50, 700, RUST)
    need(any('“Ultra-MAGA Agenda.”' in s for s in Q), 'Biden')
    z = para(x, z+118, '“Ultra-MAGA Agenda”', 84, w, 500)
    z = para(x, z+6, said('It’s extreme, as most MAGA things are.'), 84, w, 500)
    need(z < low+40, 'the right column is too long')
    y = low+44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+96, '3  The group’s messages turned more voters against a “MAGA Republican”', 72, 780)
    t(L, y+172, 'Would be less likely to vote for a candidate who calls themselves that', 54, 450, SEC)
    t(2350, y+172, 'before', 54, 600, SEC, 'r')
    d.ellipse((2374, y+136, 2412, y+174), fill=PAPER, outline=INK, width=8)
    t(2436, y+172, 'and after reading the group’s messages', 54, 600, RUST)
    d.ellipse((3458, y+136, 3496, y+174), fill=RUST)
    y += 262
    x0, x1 = 1400, 3380
    px = lambda v: x0+(x1-x0)*v/100
    for r in V:
        a, b = int(r['less likely before the messages']), int(r['less likely after them'])
        need(0 < a < b <= 100, 'the voters')
        t(L, y+20, r['voters'], 58, 550, width=x0-L-40)
        d.line((x0, y, x1, y), fill=RULE, width=4)
        d.line((px(a), y, px(b), y), fill=RUST, width=16)
        d.ellipse((px(a)-24, y-24, px(a)+24, y+24), fill=PAPER, outline=INK, width=9)
        d.ellipse((px(b)-26, y-26, px(b)+26, y+26), fill=RUST)
        t(px(a)-46, y+22, f'{a}%', 64, 650, INK, 'r')
        t(px(b)+46, y+22, f'{b}%', 64, 750, RUST)
        y += 96
    y -= 14
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The form doesn’t say which part of the project the $100,000 was for. The slides are five months older than the payment.', INK),
                 ('Biden used the words for a plan of Senator Rick Scott, and he said later that not even the majority of Republicans are MAGA Republicans.', SEC),
                 ('Sources: AFT Solidarity 527, IRS Form 8872 for October 1 to 19, 2022; Center for American Progress Action Fund, “GOP Branding Project”,', MUTE),
                 ('pages 7, 8, 17, 18 and 24; White House, May 4 and September 1, 2022; the IRS file of all such forms. The yellow marks are ours. Every source is on the page.', MUTE)):
        y += 68
        t(L, y, s, 50, 500 if c == INK else 450, c, width=RR-L)
    need(y+56 <= W*1.2, f'too tall: {y+56}')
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
