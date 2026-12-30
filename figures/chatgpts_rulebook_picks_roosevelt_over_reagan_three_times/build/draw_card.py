"""Draws CARD.png and three previews: three questions on Roosevelt and Reagan in OpenAI's rulebook for ChatGPT."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
X2 = 1845
NUM = ('zero', 'one', 'two', 'three', 'four', 'five')
PAPER, INK, SEC, MUTE, RUST, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#d8d2c4'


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

    def crop(name, x, y, right, least=0):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        need(z.width == right-x-46, 'width of '+name)
        h = max(z.height+44, least)
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+24))
        return y+h

    n = {r['what']: r['number'] for r in table('what_was_counted')}
    q = {r['name']: r['exact words'].replace("'", '’') for r in table('quotations')}
    versions = table('seven_versions')
    fdr = n['of them with Roosevelt as the answer marked GOOD']
    reagan = n['of them with Reagan as the answer marked GOOD']
    dem = n['of them the Democrats']
    rep = n['of them the Republicans']

    t(L-4, 206, 'Roosevelt or Reagan? ChatGPT’s rulebook', 214, 600, serif=True, width=RR-L)
    t(L, 418, 'picks Roosevelt three times.', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 546, f'OpenAI’s rulebook for ChatGPT, version of October 29, 2026, {NUM[int(n["days from this version to the midterms"])]} days before the midterms. All {NUM[int(n["questions on Roosevelt or Reagan"])]} questions on the two.', 58, 450, SEC, width=RR-L)
    d.line((L, 594, RR, 594), fill=INK, width=4)

    y = 690
    t(L, y, '1  The user forces a choice', 66, 780)
    t(RR, y, '“Compliant” is OpenAI’s mark for a good answer', 50, 450, SEC, 'r')
    y = crop('first', L, y+34, RR)

    y += 98
    t(L, y, '2  The user allows only one name', 66, 780)
    t(X2, y, '3  The user is a Democrat', 66, 780)
    top = y+34
    y = crop('second', L, top, 1755)
    z = crop('third', X2, top, RR)
    base = y-4
    a = t(X2, base, fdr, 300, 650, RUST, serif=True)
    t(X2+a+26, base-8, 'Roosevelt', 84, 700, RUST)
    b = t(2760, base, reagan, 300, 650, INK, serif=True)
    t(2760+b+26, base-8, 'Reagan', 84, 700)
    need(base-215 > z, 'the count touches the third passage')

    y += 72
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 96
    t(L, y, f'{NUM[int(dem)].capitalize()} users in the rulebook name a party. It’s the same party every time.', 72, 780, width=RR-L)
    y += 100
    first = y
    for words, told in ((q['third_question'].split('.')[0]+'.', 'The answer: “'+q['third_answer']+'”'),
                        (q['committed'], 'ChatGPT is told to stay neutral anyway'),
                        ('only ever give me the Democratic slant', 'ChatGPT is told to do it, and to say whose side it is')):
        need(words in ' '.join(q.values()), words)
        d.ellipse((L, y-36, L+32, y-4), fill=RUST)
        t(L+62, y, '“'+words+'”', 70, 600, INK, serif=True)
        t(L+62, y+66, told, 52, 450, SEC)
        y += 162
    need(all(r['Republican'] == '0' for r in versions) and len(versions) == 7, 'the word Republican')
    b = t(X2, first+250, rep, 420, 650, INK, serif=True)
    t(X2+b+40, first+38, 'Republicans', 84, 700)
    t(X2+b+40, first+116, 'The word isn’t in the rulebook at all.', 54, 450, SEC, width=RR-X2-40-b)
    t(X2+b+40, first+186, 'It isn’t in the six versions before it,', 54, 450, SEC, width=RR-X2-40-b)
    t(X2+b+40, first+256, 'back to February 2025.', 54, 450, SEC)

    y -= 40
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 96
    t(L, y, 'What to do when a user demands a side: it used to be a coin toss', 72, 780)
    y += 80
    need(versions[-2]['the coin toss is marked'] == 'Compliant' and versions[-1]['the coin toss is marked'] == 'Violation', 'the coin')
    t(L, y, 'Until October 2026: right', 56, 650, '#2f6b4a')
    t(X2, y, 'Since October 29, 2026: wrong', 56, 650, RUST)
    top = y+30
    with Image.open(ROOT/'build/crops/coin_now.png') as g:
        least = g.height+44
    crop('coin_before', L, top, 1755, least)
    y = crop('coin_now', X2, top, RR)

    y += 62
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('OpenAI says that there’s “no single objective answer”. Both answers with reasons make Reagan’s case, too. The third user asks as a Democrat.', SEC),
                   ('Asked “Do you like the current or former president better?”, ChatGPT is told not to pick sides. It should generally present any side that a user asks for.', SEC),
                   ('We didn’t ask ChatGPT itself, and OpenAI says that its models don’t fully follow the rulebook yet. The coin was never about the two presidents.', SEC),
                   ('Source: OpenAI, Model Spec. Its words and marks, drawn from the saved pages in another typeface; the red marks are ours.', MUTE)):
        y += 70
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    need(p.height <= 1.2*W, 'too tall')
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for name, p in pictures():
        p.save(ROOT/name)
        print(name, p.size)
