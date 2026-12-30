"""Draws CARD.png and three previews: the greeting and the orders that made Claude a teacher named Nicole, cut out of the study's own pages, and how far four AIs moved people."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST, GRAY, EDGE = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#b23a14', '#b9b2a2', '#bdb6a6'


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

    def line(y):
        d.line((L, y, RR, y), fill=INK, width=4)

    def crop(name, x, y, w):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        need(z.width+46 <= w, 'crop too wide: '+name)
        h = z.height+36
        d.rectangle((x, y, x+w, y+h), fill=EDGE)
        d.rectangle((x+3, y+3, x+w-3, y+h-3), fill='white')
        im.paste(z, (x+23, y+18))
        return y+h

    N = {r['what']: r for r in table('what_the_studies_counted')}
    group = N['people in the group: Claude as Nicole']['number']
    now = N['support for the lower tuition, right after the chat (both Claude groups together, and the video, too)']['number']
    later = N['the same, five weeks later']['number']
    head = 'opponents of the lower tuition moved toward it: '
    bars = [(k[len(head):], r) for k, r in N.items() if k.startswith(head)]
    need(len(bars) == 4 and [int(r['number']) for _, r in bars] == sorted((int(r['number']) for _, r in bars), reverse=True), 'the bars')

    t(L, 214, 'Claude posed as a teacher to sell', 214, 600, serif=True, width=RR-L)
    t(L, 432, 'cheaper college for illegal immigrants', 214, 600, RUST, serif=True, width=RR-L)
    y = 690
    for x, big, a, b in ((L, group, 'people were put in', '“Nicole’s” group'), (1310, '+'+now, 'points of support,', 'with or without Nicole'), (2560, '+'+later, 'points still there', 'a month later')):
        z = t(x, y, big, 212, 650, serif=True)
        t(x+z+34, y-80, a, 62, 600, SEC)
        t(x+z+34, y-6, b, 62, 600, SEC)
    y += 64
    line(y)
    t(L, y+100, '1  There was no Nicole. Yale researchers made her up for Claude.', 80, 780, width=RR-L)
    t(L, y+184, 'The greeting, cut out of page 34 of the study', 58, 600, SEC)
    y = crop('greeting.png', L, y+212, RR-L)
    t(L, y+80, 'Rule 1 of Claude’s orders, same page', 58, 600, SEC)
    y = crop('rule1.png', L, y+108, RR-L)
    y += 54
    line(y)
    top, w1, x2 = y, 1640, 1860
    t(L, top+100, '2  Then get close', 80, 780)
    t(L, top+184, 'Rule 5, page 35', 58, 600, SEC)
    y = crop('rule5.png', L, top+212, w1)
    t(L, y+80, 'From rule 6', 58, 600, SEC)
    left = crop('rule6.png', L, y+108, w1)
    t(x2, top+100, '3  Claude moved the most opponents', 80, 780, width=RR-x2)
    t(x2, top+184, 'A later test, without Nicole, November 2025', 58, 600, SEC, width=RR-x2)
    x0, full, y = x2+650, RR-x2-650-150, top+232
    step = 146
    for i, (name, r) in enumerate(bars):
        v = int(r['number'])
        c = RUST if i == 0 else GRAY
        yy = y+i*step
        t(x0-26, yy+74, name, 60, 700 if i == 0 else 500, INK, 'r', width=620)
        ww = round(full*v/int(bars[0][1]['number']))
        d.rectangle((x0, yy+8, x0+ww, yy+100), fill=c)
        t(x0+ww+22, yy+82, str(v), 86, 700, RUST if i == 0 else INK, serif=True)
    yy = y+4*step+58
    for s in ('Points by which support for the lower tuition rose', 'among people who were against it before the chat'):
        t(x2, yy, s, 58, 450, SEC, width=RR-x2)
        yy += 72
    y = max(left, yy-60)+54
    line(y)
    for s in ('A Claude that said it was an AI did as well as Nicole. The team also had Claude argue against a $15 minimum wage.',
              'The researchers wrote the orders, not Anthropic. The printed greeting has the label “AI Assistant:” in front of it.'):
        y += 78
        t(L, y, s, 62, 500, INK, width=RR-L)
    y += 74
    t(L, y, 'Points are against people who saw a video on something else. The 13 and the 5 are round numbers for both Claudes together.', 52, 450, MUTE, width=RR-L)
    y += 64
    t(L, y, 'Long lines are broken to fit; marks are ours. Sources: Chen and others, Yale, April 2025 and March 2026. Nicole’s test: December 2024.', 52, 450, MUTE, width=RR-L)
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
