"""Draws CARD.png and three previews: whom the ads were for as CARE prints it, its seven ad series of 2021 on a time line, two more passages, words counted."""
import csv
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#a9a294', '#f6df8e'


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

    S, Q = table('the_series'), {r['what']: r['exact words'] for r in table('quotations')}
    n = {r['word']: r['times'] for r in table('words_on_the_eight_pages')}
    ser = {r['series']: r for r in S}

    def crop(name, x, y, x2, k):
        """a cut-out in a thin frame from x to x2"""
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        need(z.width+50 <= x2-x, 'crop too wide: '+name)
        d.rectangle((x, y, x2, y+z.height+44), fill='#ffffff', outline='#bdb6a6', width=3)
        im.paste(z, (x+26, y+22))
        return y+z.height+44

    s1, s2 = 'Facebook helped CARE target conservatives', 'without a college degree'
    size = 206
    while d.textlength(s1, font=font(size, 600, True)) > RR-L:
        size -= 1
    t(L, 192, s1, size, 600, serif=True)
    t(L, 192+size*1.03, s2, size, 600, RUST, serif=True)
    y = round(192+size*1.03+108)
    t(L, y, 'CARE is a charity. These were its ads for the Covid vaccine on Facebook and Instagram in 2021.', 62, 450, SEC, width=RR-L)
    y += 46
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+92, '1  Who was shown the ads, cut out of CARE’s page', 66, 780)
    y += 130
    low = crop('audience', L, y, 2560, .995)
    t(L, low+68, 'This series ran from November 10 to December 5, 2021. The yellow is ours.', 54, 500, SEC, width=2460)
    x = 2640
    for a, b, c, dy, col in ((ser['Faith leaders, doctors, celebrities']['ads donated'], 'in ads donated by Facebook', 'for the July series', 118, INK),
                        (ser['Seven veterans']['people reached'], 'people reached by the series', 'for conservatives with veterans', 470, RUST)):
        t(x, y+dy, a, 168, 640, col, serif=True, width=RR-x)
        t(x, y+dy+84, b, 56, 500, SEC, width=RR-x)
        t(x, y+dy+150, c, 56, 500, SEC, width=RR-x)
    y = max(low+106, y+650)
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+94, '2  Until August CARE picked people by state and age. From September, by politics, too.', 66, 780, width=RR-L)
    top, x0, x1, d0, d1 = y+240, 1130, 3380, date(2021, 4, 1), date(2022, 2, 1)

    def at(day):
        return x0+(x1-x0)*(day-d0).days/(d1-d0).days
    rh = 142
    bottom = top+rh*len(S)
    for m in range(10):
        a = date(2021+(m+3)//12, (m+3) % 12+1, 1)
        b = date(2021+(m+4)//12, (m+4) % 12+1, 1)
        d.line((at(a), top-14, at(a), bottom), fill=RULE, width=3)
        t((at(a)+at(b))/2, top-34, a.strftime('%b'), 50, 500, MUTE, a='m')
    d.line((at(d1), top-14, at(d1), bottom), fill=RULE, width=3)
    for day, lines in ((date(2021, 11, 9), ('Nov. 9: Facebook says it will end', 'ad options on “political beliefs”')), (date(2022, 1, 19), ('Jan. 19, 2022:', 'the end takes effect'))):
        d.line((at(day), top, at(day), bottom+30), fill=INK, width=6)
        for i, s in enumerate(lines):
            t(at(day)+14 if day.month == 11 else RR, bottom+86+i*62, s, 52, 650, a='r')
    for i, r in enumerate(S):
        yy = top+i*rh
        if i:
            d.line((L, yy, x1, yy), fill=RULE, width=2)
        hot = r['politically conservative'] == 'yes'
        t(L, yy+62, r['series'], 62, 740, RUST if hot else INK, width=x0-L-30)
        t(L, yy+122, r['shown to'], 52, 500, RUST if hot else SEC, width=x0-L-30)
        july = len(r['first day']) == 7
        a, b = (date(2021, 7, 1), date(2021, 7, 31)) if july else (date.fromisoformat(r['first day']), date.fromisoformat(r['last day']))
        lab = 'July' if july else f"{a.strftime('%b')} {a.day} to {b.strftime('%b')} {b.day}"
        e = at(b)+(x1-x0)/(d1-d0).days
        d.rectangle((at(a), yy+38, e, yy+106), fill=RUST if hot else PALE)
        if hot:
            w = d.textlength(lab, font=font(50, 600))
            d.rectangle((at(a)-30-w, yy+44, at(a)-22 if a.day == 10 else at(a)-10, yy+104), fill=PAPER)
            t(at(a)-24, yy+90, lab, 50, 600, RUST, a='r')
        else:
            d.rectangle((e+8, yy+44, e+26+d.textlength(lab, font=font(50, 500)), yy+104), fill=PAPER)
            t(e+18, yy+90, lab, 50, 500, SEC)
    y = bottom+196
    d.line((L, y, RR, y), fill=INK, width=4)

    top, x2 = y, 2360
    t(L, top+94, '3  Facebook’s tools, in CARE’s words', 66, 780)
    t(L, top+178, 'The veterans’ ads, September', 54, 600, SEC)
    yy = crop('meta', L, top+208, 2240, .585)
    t(L, yy+72, 'The July ads', 54, 600, SEC)
    yy = crop('comment', L, yy+102, 2240, .585)
    t(x2, top+94, '4  CARE’s eight pages on these ads', 66, 780, width=RR-x2)
    y4 = top+290
    for w in ('conservative', 'liberal', 'progressive'):
        c = RUST if n[w] != '0' else INK
        t(x2, y4, '“'+w+'”', 92, 560, c, serif=True)
        t(RR, y4+10, n[w], 150, 640, c, a='r', serif=True)
        d.line((x2, y4+56, RR, y4+56), fill=RULE, width=3)
        y4 += 190
    t(x2, y4-40, 'times the word is printed', 54, 500, SEC)
    d.line((x2-60, top+40, x2-60, max(yy, y4)), fill=RULE, width=3)
    y = max(yy, y4)+48
    d.line((L, y, RR, y), fill=INK, width=4)
    need('70%' in Q['still hesitant'], '70%')
    for s, c in (('CARE published this itself. It says that conservatives had the most doubts: 70% of those it was after were still hesitant in November.', SEC),
                 ('One of the seven veterans, Admiral William McRaven, calls himself a conservative. The first series went by state and reached 17.4 million people.', SEC),
                 ('CARE hoped that the July ads would move “more conservative adults”. It says that they were shown to adults 18 to 65 in 14 states.', SEC),
                 ('CARE doesn’t say which of Facebook’s options it used. Sources: CARE, care.org, July 1, 2021, to April 26, 2022; Voice of America, Nov. 9, 2021.', MUTE)):
        y += 74
        t(L, y, s, 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
