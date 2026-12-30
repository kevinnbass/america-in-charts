"""Draws CARD.png and three previews: one slide of a study on young men, the grant behind it, the page on the video that lowered belief in democracy, and two more lines."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#e1dcd0', '#b23a14', '#f6df8e'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def curly(s):
    return s.replace("'", '’')


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.84, x2+8, y+size*.26), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    Q = {r['what']: r['exact words'] for r in table('quotations')}
    G = [r for r in table('the_grant') if r['what the return lists'] == 'paid in the year']
    need(len(G) == 1, 'one grant paid')
    paid, assets = int(G[0]['dollars']), int(G[0]['assets at the end of the year, dollars'])

    t(L, 200, '“'+curly(Q['belief 4'])+'”', 206, 600, serif=True, width=RR-L)
    t(L, 400, 'is on a slide about “toxic beliefs”', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 512, f'Page 42 of a study on young men aged 18 to 24, April 16, 2025. A ${assets/1e9:.0f} billion foundation paid ${paid:,} for the project.', 58, 450, SEC, width=RR-L)
    d.line((L, 556, RR, 556), fill=INK, width=4)
    t(L, 646, '1  The slide: five beliefs, and “toxic” above and below them', 66, 780)
    with Image.open(ROOT/'build/crops/slide42.png') as z:
        z = z.convert('RGB').resize((RR-L-6, round(z.height*(RR-L-6)/z.width)), Image.Resampling.LANCZOS)
    y = 684
    d.rectangle((L, y, RR, y+z.height+6), fill='#bdb6a6')
    im.paste(z, (L+3, y+3))
    y += z.height+6
    z = t(L, y+72, 'The slide doesn’t say which of the five are the toxic ones.', 58, 700, INK)
    t(L+z+30, y+72, 'It has no key to the colors of its dots. The red marks are ours.', 52, 500, SEC, width=RR-L-z-30)
    y += 108
    d.line((L, y, RR, y), fill=INK, width=4)
    top, x2, w1, w2 = y, 1400, 1160, RR-1400
    # the grant
    t(L, top+92, '2  What the foundation paid', 66, 780)
    t(L, top+318, f'${paid:,}', 262, 700, RUST, serif=True, width=w1)
    y = para(L, top+420, f'paid by the Freedom Together Foundation, which had ${assets/1e9:.2f} billion at the end of 2024. Its tax return says what for:', 54, w1, 500, SEC, 1.28, False)
    q = Q['purpose of the grant']
    s = q[q.index('REACH AND'):].rstrip('.')
    y1 = para(L, y+30, '“'+s+'”', 62, w1, 520, lh=1.2, mark='TEEN BOYS AND YOUNG MEN')
    # page 45, two cuts and the two statements below zero
    t(x2, top+92, '3  One test video did the opposite of what was paid for', 66, 780, width=w2)

    def cut(n, x, y, w):
        with Image.open(ROOT/'build/crops'/(n+'.png')) as z:
            z = z.convert('RGB').resize((w-6, round(z.height*(w-6)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+w, y+z.height+6), fill='#bdb6a6')
        im.paste(z, (x+3, y+3))
        return y+z.height+6

    y = cut('page45_sentence', x2, top+128, w2)+14
    wb = 1660
    y2 = cut('page45_bars', x2, y, wb)
    x3 = x2+wb+28
    t(x3, y+42, 'Below zero:', 46, 800, RUST, width=RR-x3)
    z = para(x3, y+98, '“'+curly(Q['below zero 1'])+'”', 47, RR-x3, 520, lh=1.09)
    z = para(x3, z+16, '“'+curly(Q['below zero 2'])+'”', 47, RR-x3, 520, lh=1.09)
    y = max(y2, z-40)
    t(x2, y+58, 'Page 45. What the video said: “'+Q['video on the system']+'.”', 52, 600, INK, width=w2)
    t(x2, y+118, 'Blue: three statements on loneliness and society. Page 43 adds “(disagree)” to the last one here.', 46, 500, SEC, width=w2)
    y = max(y+140, y1)
    d.line((x2-60, top+40, x2-60, y-20), fill=RULE, width=3)
    d.line((L, y, RR, y), fill=INK, width=4)
    # two more lines
    bot, top, low = Q['bot, opening'].split(' … ')[0], y, 0
    for x, w, head, sub, s, m in (
            (L, 1580, '4  A chatbot', 'to a young man who told it about his loneliness', '“'+curly(Q['bot, its story'])+'”', 'a bit about my story …”'),
            (1840, RR-1840, '5  An earlier report', 'on boys and men of color', '“'+Q['Fox News']+'”', 'places like Fox News”')):
        z = t(x, top+88, head, 66, 780, RUST)
        t(x+z+26, top+88, sub, 50, 500, MUTE, width=w-z-26)
        low = max(low, para(x, top+168, s, 64, w, 480, mark=m, lh=1.16))
    y = low-40
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 10
    for s, w, c in ((f'What speaks against a big reading: “{Q["belief 1"]}” is on the list, too, and that is a harmless line.', 600, INK),
                    (f'The chatbot had introduced itself: “{curly(bot)}”. The study was on men of 18 to 24, not on boys.', 480, SEC),
                    (f'The study was made to prevent radicalization and violence. And the report itself advises: “{curly(Q["advice"])}”', 480, SEC),
                    ('The firm made the video in panel 3 to test this very effect, and it lists the effect under “unintended consequences”.', 480, SEC),
                    ('Sources: Story Strategy Group, “Engaging Young Men Before Extremists Do”, pages 42 to 45, 48, 49, 59; Worthy Strategy Group, April 2024, page 18; Form 990-PF for 2024.', 450, MUTE)):
        y += 70
        t(L, y, s, 58, w, c, width=RR-L)
    need(y+50 <= H, f'too tall: {y+50}')
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
