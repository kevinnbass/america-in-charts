"""Draws CARD.png and three previews: four passages cut out of the award entry, and the five groups with what the two documents say was made for each."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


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

    def crop(name, y):
        y = int(y)
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        h = z.height+36
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+(RR-L-z.width)//2, y+18))
        return y+h

    G, Q = table('the_five_groups'), table('quotations')
    need(len(G) == 5 and [g['defined by (our word)'] for g in G].count('values') == 1, 'the five groups')
    budget = next(q['exact words'] for q in Q if q['what'] == 'the budget').split('campaign\'s ')[1].split('-million')[0]

    t(L, 200, 'Washington State’s vaccine target group:', 206, 600, serif=True, width=RR-L)
    t(L, 416, '“people with conservative values”', 226, 600, RUST, serif=True, width=RR-L)
    t(L, 528, 'One of five groups in the state’s Covid vaccine campaign, named by its ad agency in an award entry of 2022', 60, 450, SEC, width=RR-L)
    d.line((L, 574, RR, 574), fill=INK, width=4)
    t(L, 672, '1  The target audience, cut out of the entry', 72, 780)
    y = crop('target', 712)
    z = t(L, y+186, f'${budget} million', 206, 700, serif=True)
    t(L+z+60, y+104, 'was the budget of the whole campaign, for all adults in the state.', 64, 600, width=RR-L-z-60)
    t(L+z+60, y+184, 'The entry doesn’t say how much went to any one group.', 64, 450, SEC, width=RR-L-z-60)
    y += 244
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  Only one of the five groups is defined by its values', 72, 780)
    y += 186
    X = (L, 1235, 1745, 2990)
    for x, s in zip(X, ('The group', 'Defined by', 'Its own campaign, in the two documents', 'Behind the state')):
        t(x, y, s, 54, 600, MUTE, width=RR-x)
    y += 26
    for g in G:
        cons, h = g['defined by (our word)'] == 'values', 142
        d.line((L, y, RR, y), fill=RULE, width=3)
        if cons:
            d.rectangle((L-24, y+2, RR+24, y+h), fill=MARK)
        b, wt, c = y+95, 780 if cons else 520, RUST if cons else INK
        t(X[0], b, g['group'], 72, wt if cons else 620, c, width=X[1]-X[0]-36)
        t(X[1], b, g['defined by (our word)'], 68, wt, c, width=X[2]-X[1]-36)
        none = g['campaign of its own'] == 'None named'
        t(X[2], b, g['campaign of its own'], 68, wt, c if cons or not none else SEC, width=X[3]-X[2]-40)
        a, z = g['percent behind the state in May 2021'], g['percent behind the state in January 2022']
        t(X[3], b, f'{a}%, then {z}%' if a else 'No number', 68, wt, c if cons or a else SEC, width=RR-X[3])
        y += h
    d.line((L, y, RR, y), fill=RULE, width=3)
    t(L, y+68, 'The entry’s reason for all five: “lower vaccination rates”. Last column: May 2021, then January 2022, from the entry.', 54, 450, SEC, width=RR-L)
    y += 112
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '3  How it studied them, on the same page', 72, 780)
    y += 124
    for lab, name in (('The focus groups', 'focus'), ('The partner in the polls', 'gates'), ('What the research found among the state’s residents', 'pharma')):
        t(L, y+58, lab, 58, 620, SEC)
        y = crop(name, y+80)+18
    y += 20
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, c in (('The campaign was for everybody, and the five groups had lower vaccination rates. Black and Hispanic residents were in focus groups, too.', 600, INK),
                     ('An award entry is the agency’s own account, and it calls its campaigns for two groups “examples”: there may have been more.', 450, SEC),
                     ('Sources: C+C’s award entry, Public Relations Society of America, 2022; Bull’s-Eye Award presentation, August 2022. The marks are ours.', 450, MUTE)):
        y += 74
        t(L, y, s, 54, wt, c, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
