"""Draws CARD.png and three previews: the six pieces of advice of a study of 3,467 conservatives, and what the scholar who presented it said."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14'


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

    def frame(name, y, width):
        """one cut-out in a white frame"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((L, y, L+width+84, y+z.height+76), fill='#bdb6a6')
        d.rectangle((L+4, y+4, L+width+80, y+z.height+72), fill='white')
        im.paste(z, (L+42, y+38))
        return y+z.height+76

    Q, N = {r['what']: r['exact words'] for r in table('quotations')}, {r['what']: r['count'] for r in table('what_was_counted')}
    rooms, people, talks, six = N['newsrooms that took part'], N['people surveyed'], N['long interviews'], N['pieces of advice']
    need((rooms, people, talks, six) == ('27', '3,467', '91', '6') and people in Q['how many took part'] and talks in Q['the interviews'], 'the numbers')
    need(Q['advice 4'] == 'Focus on story facts, not interpretation.' and 'only one side' in Q['advice 6'] and 'is necessary in a story' in Q['on facts and interpretation'] and 'very different from what I would consider bias' in Q['on bias'] and 'not just conservatives, but people in general' in Q['people in general'], 'the words')

    t(L, 250, f'They asked {people} conservatives', 272, 600, serif=True, width=RR-L)
    t(L, 522, 'how to win back their trust', 272, 600, RUST, serif=True, width=RR-L)
    t(L, 664, '“Re-engaging the Right”, a study by the University of Texas and Trusting News, a group that trains newsrooms', 72, 450, SEC, width=RR-L)
    y = 718
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '1  2021: the six pieces of advice that came out of it', 78, 780, width=RR-L)
    y0 = y+148
    y = frame('advice.png', y0, 2500)
    x = L+2584+80
    step = (y-y0)/3
    for i, (n, a, b) in enumerate(((rooms, 'local newsrooms', 'took part'), (people, 'conservatives', 'filled in the survey'), (talks, 'of them gave', 'long interviews'))):
        k = round(y0+step*i)
        t(x, k+230, n, 300, 700, RUST if n == people else INK, serif=True, width=RR-x)
        t(x, k+334, a, 64, 600, SEC, width=RR-x)
        t(x, k+412, b, 64, 600, SEC, width=RR-x)
    y += 52
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+104, '2  April 2022: the scholar who presented the study, to journalists', 78, 780, width=RR-L)
    t(L, y+206, 'On what the conservatives call bias', 66, 600, RUST)
    y = frame('bias.png', y+238, RR-L-84)
    t(L, y+92, 'On the wish for facts, not interpretation', 66, 600, RUST)
    y = frame('necessary.png', y+124, RR-L-84)
    t(L, y+84, 'Asked if this goes for other groups, too: on this point conservatives were different', 62, 600, RUST, width=RR-L)
    t(L, y+170, '“'+Q['on what some of them want']+'”', 84, 650, serif=True, width=RR-L)
    y += 206
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The newsrooms did ask. The scholar told journalists to listen, and not to throw out everything that they said about bias.', SEC),
                   ('The people surveyed were from the audiences of these newsrooms, not a sample of all conservatives. Yellow is ours.', SEC),
                   ('Sources: WCPO, Cincinnati, Aug. 16, 2021; International Symposium on Online Journalism, April 2022, transcript of day 2.', MUTE)):
        y += 74
        t(L, y, s, 56, 450, col, width=RR-L)
    y += 60
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, int(y)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
