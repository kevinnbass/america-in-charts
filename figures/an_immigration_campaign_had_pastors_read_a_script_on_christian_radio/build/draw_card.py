"""Draws CARD.png and three previews: passages cut out of a plan of the National Immigration Forum Action Fund, its polls, and the sums."""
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
    grants = [r for r in table('grants_2013') if r['named as a member of the coalition by The Christian Post'] == 'yes']
    polls = table('polls_2013')

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        d.rectangle((L, y, L+z.width+5, y+z.height+29), fill='#bdb6a6')
        d.rectangle((L+3, y+3, L+z.width+2, y+z.height+26), fill='#ffffff')
        im.paste(z, (L+3, y+15))
        return y+z.height+30

    def rule(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    districts, states = Q['where the ads ran'].split(' in ')[1].split()[0], Q['where the ads ran'].split(' across ')[1].split()[0]
    million = Q['what the ads cost'].split(' over ')[1]
    points = Q['the test, the ad'].split('-point')[0].split()[-1]
    gifts = sum(int(r['dollars']) for r in grants)
    act = Q['against, ready to act'].split('(')[1].split(')')[0]
    need((districts, states, million, points, len(grants), act) == ('65', '20', '$1 million', '21', 4, '22% to 26%'), 'the numbers of the documents')
    t(L, 196, 'An immigration campaign had pastors', 206, 600, serif=True, width=RR-L)
    t(L, 402, 'read a script on Christian radio', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 508, 'The ads ran in 2013. A plan of 2017 by the action fund of the National Immigration Forum, a pro-immigration group, tells how they worked.', 58, 450, SEC, width=RR-L)
    rule(552)

    t(L, 644, '1  “An evangelical pastor reading a script”: page 1 of the plan', 76, 780)
    y = crop('script.png', 684)
    top = y+44
    cols = ((L, 1010, million+'+', RUST, 'for the coalition’s ads,', 'print and Spanish radio included'),
            (1240, 380, districts, INK, 'target districts', 'for the radio ads'),
            (1760, 380, states, INK, 'states', 'for the radio ads'),
            (2280, 1220, f'${gifts:,}', INK, 'from the Forum to four groups in', 'the coalition in 2013, for general support'))
    for x, w, s, c, a, b in cols:
        t(x, top+176, s, 216, 700, c, serif=True, width=w)
        t(x, top+254, a, 52, 550, SEC, width=w)
        t(x, top+316, b, 52, 550, SEC, width=w)
        if x > L:
            d.line((x-60, top+10, x-60, top+316), fill=RULE, width=4)
    y = top+362
    rule(y)

    t(L, y+94, f'2  A test of one ad: up {points} points. Without the religious words: no effect', 76, 780, width=RR-L)
    t(L, y+176, 'White born-again Christians for deportation who would sign a petition against reform: nearly 50% after the ad without them, 30% after this one.', 56, 600, SEC, width=RR-L)
    y = crop('test.png', y+206)+40
    rule(y)

    t(L, y+94, '3  Evangelical Republicans moved toward reform while other Republicans moved away', 76, 780, width=RR-L)
    t(L, y+176, 'Share opposed to immigration reform, by the professor’s study', 56, 600, SEC)
    top, half = y+226, 1640
    for k, r in enumerate(polls):
        x, c = L+k*(half+120), (RUST, SEC)[k]
        t(x, top+50, r['who'], 60, 750, c)
        for j, m in enumerate(('February 2013', 'February 2014')):
            v, by = int(r[m+', opposed (percent)']), top+88+j*104
            t(x, by+60, m, 52, 550, SEC)
            d.rectangle((x+430, by, x+430+v*17, by+84), fill=c if j else ('#dda58f', '#b9b4a8')[k])
            t(x+430+v*17+24, by+66, f'{v}%', 72, 750, c)
    y = top+88+2*104+32
    rule(y)

    t(L, y+94, '4  What the plan wants next: affirm your values, then redirect you', 76, 780, width=RR-L)
    y = crop('redirect.png', y+134)+40
    rule(y)
    for s, col in (('The Forum says that the evangelical leaders in the coalition made “each and every decision”.', SEC),
                   ('A pastor who recorded an ad wanted to be “the voice for those who are voiceless”.', SEC),
                   (f'Hardly more people were ready to act: {act}. The 21 points are the plan’s own number.', SEC),
                   ('For opposition among white evangelical Republicans, The Christian Post reports 62% in February 2013 and 50% in February 2014.', SEC),
                   ('Sources: the plan, a draft of Jan. 19, 2017, pages 1, 2 and 4; Michele Margolis, The Journal of Politics, 2018;', MUTE),
                   ('The Christian Post, 2013 and 2014; the coalition’s press release, 2013; the Forum’s tax return for 2013. The marks are mine.', MUTE)):
        y += 72
        t(L, y, s, 51, 450, col, width=RR-L)
    need(y+48 <= 1.2*W, f'too tall: {y+48}')
    return im.crop((0, 0, W, int(y+48)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
