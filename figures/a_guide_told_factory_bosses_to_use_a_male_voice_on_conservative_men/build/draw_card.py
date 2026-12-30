"""Draws CARD.png and three previews: page 28 of a guide for factory bosses, the test behind it, and what else it tells them."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#d8d2c4'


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

    def para(x, y, s, size, width, w=480, c=INK, lh=1.24):
        f, line = font(size, w, True), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                line, y = z, y+size*lh
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y

    def crop(name, x, y, w, h):
        """the cut-out as wide as the frame, on white, in a frame of one height"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((w-36, round(z.height*(w-36)/z.width)), Image.Resampling.LANCZOS)
        need(z.height <= h-20, 'crop too tall')
        d.rectangle((x, y, x+w, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+18, y+(h-z.height)//2))

    Q = {r['what']: r for r in table('quotations')}
    T = table('the_test')

    t(L, 214, 'Guide tells factory bosses:', 216, 600, serif=True, width=RR-L)
    t(L, 436, '“Use a male voice” on conservative men', 216, 600, RUST, serif=True, width=RR-L)
    t(L, 560, 'It is about talking workers into the COVID shot. Written in June 2021 for the bosses of America’s factories.', 66, 500, SEC, width=RR-L)
    d.line((L, 612, RR, 612), fill=INK, width=4)
    w1, gap = 1936, 50
    x2, w2 = L+w1+gap, RR-L-w1-gap
    t(L, 712, '1  Page 28: how to pick the voice', 72, 780, width=w1)
    t(x2, 712, '2  Same page: the men’s room', 72, 780, width=w2)
    crop('male_voice.png', L, 752, w1, 1270)
    crop('signs.png', x2, 752, w2, 1270)
    y = 2076
    d.line((L, y, RR, y), fill=INK, width=4)

    # left: the test; right: three more passages
    t(L, y+98, '3  The test: a woman’s voice put conservatives off', 72, 780, width=w1)
    t(L, y+168, 'How many of 100 would “probably” or “definitely” get the shot', 52, 500, SEC, width=w1)
    yy, x0, full = y+262, L+640, 1130
    for who, head in (('conservative', 'Conservatives'), ('moderate', 'Moderates')):
        t(L, yy, head, 60, 780)
        yy += 30
        for r in [r for r in T if r['politics'] == who]:
            v = float(r['percent who would get the shot'])
            hot = r['what the person got'] == 'a woman explained it' and who == 'conservative'
            d.rectangle((x0, yy, x0+full*v/100, yy+88), fill=RUST if hot else PALE)
            t(L, yy+62, r['what the person got'][0].upper()+r['what the person got'][1:], 54, 650 if hot else 500, RUST if hot else INK, width=610)
            t(x0+full*v/100+24, yy+68, f'{v:.0f}', 80, 780, RUST if hot else INK)
            yy += 106
        yy += 70
    t(L, yy-6, 'Same video, same words, only the voice changed. 1,184 people, February 2021.', 50, 600, width=w1)
    t(L, yy+62, 'The study’s estimates for a white man under 55 with a college degree.', 50, 500, SEC, width=w1)
    low = yy+62
    d.line((L+w1+gap/2, y+40, L+w1+gap/2, low+10), fill=RULE, width=3)
    t(x2, y+98, '4  What else it tells the boss', 72, 780, width=w2)
    y4 = y+196
    for lab, key, words in (
            ('Page 28, next to the male voice', 'the heading beside it', 'with audiences’ political ideologies, as well as genders, in mind'),
            ('Page 12, on politics', 'politics', 'it’s important not to draw politics into this discussion'),
            ('Page 28, on men who like risk', 'the risk', 'Don’t frame messages of non-vaccination as “risky”'),
            ('Page 43, on those who hesitate', 'personal choice', 'make space for personal choice')):
        need(words in Q[key]['exact words'], 'words: '+words)
        t(x2, y4, lab, 50, 650, SEC, width=w2)
        y4 = para(x2, y4+76, '“'+words.replace('“', '‘').replace('”', '’')+'”', 68, w2)+104
    need(y4-104 <= low+20, f'right side too long {y4-104} {low}')
    y = low+54
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (
            ('These are suggestions to bosses, not proof that a factory followed them. A business group ordered the guide, not the government. The guide also says to keep politics out.', 450, SEC),
            ('The advice on the voice rests on a real study. Its authors ask for some caution with the result on conservatives and the woman’s voice.', 450, SEC),
            ('Sources: The Manufacturing Institute and University of Florida, “Protecting the People Who Make America”, June 2021; Witus and Larson, PLOS ONE, 2022. The yellow marks are ours.', 450, MUTE)):
        y += 70
        t(L, y, s, 49, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
