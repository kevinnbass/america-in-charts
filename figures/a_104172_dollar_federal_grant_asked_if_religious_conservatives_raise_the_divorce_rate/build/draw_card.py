"""Draws CARD.png and three previews: marked lines out of three award records of the National Science Foundation, each with its sum, and the records with the word "liberals"."""
import csv
import re
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
MOVED = {'0318725'}  # the rest of award 0099097, moved from Rice to Colorado with its researcher; its $39,895 are part of the $154,921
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


def studies():
    """The records with the word "liberals", awards of one study taken together: year, title, number of awards, dollars."""
    out = {}
    for r in table('records_with_the_two_words'):
        if r['word'] == 'liberals':
            s = out.setdefault(r['title'], [r['day'][:4], 0, 0])
            s[1] += 1
            s[2] += 0 if r['award'] in MOVED else int(r['dollars in the record'])
    kind = r'^(Doctoral Dissertation Research|Dissertation Research|Collaborative Research|RAPID|EAGER|REU Site)( in Political Science)?(:| on) *'
    return [(v[0], re.sub(kind, '', k).rstrip('.'), v[1], v[2]) for k, v in out.items()]


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def crop(names, y, width):
        """cut-outs of one record in one box"""
        pics = []
        for n in names:
            with Image.open(ROOT/'build/crops'/(n+'.png')) as z:
                z = z.convert('RGB')
                pics.append(z.resize((width-60, round(z.height*(width-60)/z.width)), Image.Resampling.LANCZOS))
        h = sum(p.height for p in pics)+26*(len(pics)-1)+56
        d.rectangle((L, y, L+width, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, L+width-3, y+h-3), fill='#ffffff')
        v = y+28
        for p in pics:
            im.paste(p, (L+30, v))
            v += p.height+26
        return y+h

    A = {r['award']: r for r in table('awards')}
    n = {r['what']: int(r['count']) for r in table('what_was_counted')}
    usd = {i: int(A[i]['dollars awarded']) for i in A}

    t(L, 196, 'A $104,172 federal grant asked if', 176, 600, serif=True, width=RR-L)
    t(L, 384, 'religious conservatives raise the divorce rate', 176, 600, RUST, serif=True, width=RR-L)
    t(L, 486, 'Three studies that got awards from the National Science Foundation, in the words of its award records', 60, 450, SEC, width=RR-L)
    y = 530
    x2, wide = 2560, 2380

    def panel(y, head, names, big, lines, size):
        d.line((L, y, RR, y), fill=INK, width=4)
        t(L, y+94, head, 72, 780, width=RR-L)
        top = y+130
        low = crop(names, top, wide)
        block = size*.72+34+len(lines)*70
        v = int(top+(low-top-block)/2+size*.72)
        t(x2, v, big, size, 700, RUST, serif=True, width=RR-x2)
        v += 34
        for s in lines:
            v += 70
            t(x2, v, s, 50, 550, SEC, width=RR-x2)
        return low+44

    y = panel(y, '1  2009: why do states with more religious conservatives have more divorce?', ['divorce'], f"${usd['1003960']:,}", ['awarded in 2009', 'University of Iowa'], 230)
    y = panel(y, '2  1998, the same researcher: how much do churches hold down mothers’ pay?', ['mothers'], f"${usd['9807611']:,}", ['awarded in 1998', 'University of Iowa'], 190)
    env = usd['0819423']+usd['0819412']
    need(env == n['dollars for the study of the environmental movement'], 'the movement')
    y = panel(y, '3  2008: does the environmental movement matter?', ['movement', 'voice'], f'${env:,}', ['awarded from 2008 on', f"Drexel University, ${usd['0819423']:,}", f"Ohio State University, ${usd['0819412']:,}"], 190)

    d.line((L, y, RR, y), fill=INK, width=4)
    S = studies()
    k = n['records with the word "liberals"']
    need(sum(s[2] for s in S) == k and n['of the "liberals" records, with marriage or divorce'] == 0, 'liberals')
    t(L, y+94, f'4  The word “liberals” stands in {k} award records. Not one mentions marriage or divorce.', 72, 780, width=RR-L)
    t(RR, y+94, 'awarded', 44, 500, MUTE, 'r')
    y += 124
    for i, (year, title, many, usd1) in enumerate(S):
        y += 57
        t(L, y, year, 44, 500, MUTE)
        z = t(L+140, y, title, 44, 550, INK, width=2560)
        if many > 1:
            t(L+140+z+24, y, 'moved once, 2 records' if title.startswith('International Funding') else f'{many} awards', 42, 450, MUTE)
        t(RR, y, f'${usd1:,}', 44, 600, INK, 'r')
        if i < len(S)-1:
            d.line((L, y+16, RR, y+16), fill=RULE, width=2)
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    c = n['records with the word "conservatives"']
    for s, col in ((f'Both words stand about as often in the foundation’s award records: “conservatives” in {c}, “liberals” in {k}.', INK),
                   ('The divorce plan says its answer “can help inform policies designed to strengthen marriage”. In 2014 the same researcher published an answer:', SEC),
                   ('conservative Protestants divorce more “solely through the earlier transitions to adulthood and lower incomes”.', SEC),
                   ('Source: National Science Foundation, awards 1003960, 9807611, 0819423 and 0819412; award search of December 30, 2026. The marks are ours.', MUTE)):
        y += 64
        t(L, y, s, 48, 500 if col == INK else 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
