"""Draws CARD.png and three previews: passages cut out of two applications to Homeland Security, and the sums of the two grants."""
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

    Q = {r['what']: r['exact words'].replace("'", '’') for r in table('quotations')}
    G = {r['grant']: r for r in table('two_grants')}
    now, texas = G['EMW-2022-GR-00054'], G['EMW-2021-GR-00047']
    need(now['awarded on'] == '2022-09-18' and texas['awarded on'] == '2021-09-14', 'the days')

    def dollars(r, k):
        return f'${int(float(r[k])):,}'

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        d.rectangle((L, y, L+z.width+5, y+z.height+29), fill='#bdb6a6')
        d.rectangle((L+3, y+3, L+z.width+2, y+z.height+26), fill='#ffffff')
        im.paste(z, (L+3, y+15))
        return y+z.height+30

    ten = Q['the 10 churches'].split()[0]
    small, large = Q['the size of the churches'].split('as small as ')[1].split(' to as large as ')
    half = Q['half of each congregation'].split()[0]
    need((ten, small, large, half) == ('10', '200', '2000', '50%'), 'the numbers of the plan')
    t(L, 196, dollars(now, 'dollars awarded')+' for “disinformation” workshops', 206, 600, serif=True, width=RR-L)
    x = L+t(L, 402, 'in churches. ', 206, 600, serif=True)
    t(x, 402, 'Plan names Evangelicals.', 206, 600, RUST, serif=True, width=RR-x)
    t(L, 508, 'A terrorism prevention grant from Homeland Security, awarded in September 2022. The plan was for churches in and around Portland, Oregon.', 58, 450, SEC, width=RR-L)
    d.line((L, 552, RR, 552), fill=INK, width=4)

    t(L, 644, '1  “Specifically, Evangelical”: the plan on what a local pastor told the group', 76, 780)
    y = crop('evangelical.png', 684)
    top = y+44
    cols = ((L, 960, dollars(now, 'dollars awarded'), RUST, 'awarded to a Washington group,', dollars(now, 'dollars paid out')+' of it paid so far'),
            (1150, 330, ten, INK, 'churches in', 'the trial run'),
            (1580, 1020, f'{small}–{int(large):,}', INK, 'people in each church,', 'as the plan expected'),
            (2730, 760, half, INK, 'of each congregation was', 'the goal for taking part'))
    for x, w, s, c, a, b in cols:
        t(x, top+176, s, 216, 700, c, serif=True, width=w)
        t(x, top+254, a, 52, 550, SEC, width=w)
        t(x, top+316, b, 52, 550, SEC, width=w)
        if x > L:
            d.line((x-50, top+10, x-50, top+316), fill=RULE, width=4)
    y = top+362
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+94, '2  How it was meant to work', 76, 780)
    t(L, y+176, 'A contractor, Moonshot, would monitor posts. What the plan says next is withheld. Its report would shape the workshops.', 56, 600, SEC, width=RR-L)
    y = crop('monitor.png', y+206)
    t(L, y+82, 'People from the 10 churches would take the workshops, then hold them for everybody else, with a quiz before and after.', 56, 600, SEC, width=RR-L)
    y = crop('quiz.png', y+112)+40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+94, '3  A year earlier in Texas, religious leaders were “trusted influencers”', 76, 780, width=RR-L)
    t(L, y+176, f"{dollars(texas, 'dollars awarded')} for the county around Fort Worth. STAR is the program, for leaders of several faiths, veterans and others. TVTP is terrorism prevention.", 56, 600, SEC, width=RR-L)
    y = crop('influencers.png', y+206)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('This is a plan. No document I have shows that the workshops took place. They were to be voluntary, and a pastor there had told the group of the interest.', SEC),
                   ('The plan says that extremists in the region are on “both ends of the political spectrum”. Evangelicals are named once in it, and no other kind of Christian is.', SEC),
                   ('Sources: the applications of 2022 (pages 11, 13, 14) and 2021 (page 9), released with parts withheld; USAspending. The marks are mine.', MUTE)):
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
