"""Draws CARD.png and three previews: a sentence from the House Democrats' web page, the ad that followed, and the 35 Republicans whom one PAC attacked."""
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


def num(s):
    return int(s.strip('$').replace(',', ''))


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    O, S = table('against_35_republicans'), table('for_the_outsiders')
    N = {r['what']: r['count'] for r in table('what_was_counted')}
    against, helped = num(N['dollars against Republicans']), num(N['dollars for outsiders'])
    mil = lambda v: f'${v/1e6:.1f} million'
    need(len(O) == 35 and abs(sum(num(r['dollars']) for r in O)-against) < 20 and abs(sum(num(r['dollars']) for r in S)-helped) < 20, 'the sums')
    need(against+helped+num(N['dollars marked for a Republican, a slip']) == num(N['dollars in all lines']), 'the $8.5 million')
    her, him = N['dollars for Lynn Chapman'], N['dollars against David Flippo']
    need(num(her)+num(him) == num(N['dollars in Nevada’s 2nd District']) and any(r['Republican'] == 'David Flippo' and r['dollars'] == him for r in O) and any(r['outsider'] == 'Lynn Chapman' and r['dollars'] == her for r in S), 'Nevada')

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-80, round(z.height*(width-80)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+44
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+40, y+28))
        return y+h

    t(L, 196, 'Democrats told their allies to show', 214, 600, serif=True, width=RR-L)
    t(L, 408, 'Republican women a conservative spoiler', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 522, 'The House Democrats’ campaign arm, on its public web page about a race in Nevada, October 2026', 66, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 674, '1  What the Democrats’ page said', 74, 780)
    y = crop('page.png', L, 706, RR-L)
    t(L, y+64, 'The Nevada Independent, October 29, 2026. Lynn Chapman was the third candidate, for the Independent American Party.', 52, 450, MUTE, width=RR-L)
    y += 104
    d.line((L, y, RR, y), fill=INK, width=4)

    top, wl, xr = y, 2010, 2230
    t(L, y+100, '2  That month a PAC ran ads for her', 74, 780, width=wl)
    y1 = crop('ad.png', L, y+134, wl)
    t(xr, y+96, 'It spent in her district', 60, 600, SEC)
    t(xr, y+306, N['dollars in Nevada’s 2nd District'], 220, 700, RUST, serif=True, width=RR-xr)
    z = t(xr, y+414, her, 68, 700, serif=True)
    t(xr+z+20, y+414, 'for Chapman', 56, 500)
    z = t(xr, y+500, him, 68, 700, serif=True)
    t(xr+z+20, y+500, 'against the Republican', 56, 500, width=RR-xr-z-20)
    y = max(y1, y+500)+50
    d.line((xr-60, top+36, xr-60, y-30), fill=RULE, width=3)
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+100, f"3  The PAC spent {mil(num(N['dollars in all lines']))}: {N['Republicans attacked']} Republicans attacked, not one Democrat", 74, 780, width=RR-L)
    y += 130
    x0, full = 1010, 1900
    for lab, v, col in ((f"For {N['outsiders supported']} outsiders", helped, '#a39d8f'), ('Against Republicans', against, RUST), ('Against Democrats', num(N['dollars against Democrats']), RUST)):
        y += 90
        t(L, y, lab, 64, 700, serif=True)
        w = max(5, round(full*v/helped))
        d.rectangle((x0, y-56, x0+w, y+12), fill=col)
        t(x0+w+24, y, mil(v) if v else '$0', 66, 700, col if col == RUST else SEC, serif=True)
    y += 96
    t(L, y, f"The {len(O)} Republicans in {N['states']} states, and what it spent against each", 56, 600, SEC)
    cw, gap, base = 1093, 60, y+16
    ab = {'North Carolina': 'N.C.', 'South Carolina': 'S.C.', 'Pennsylvania': 'Pa.', 'Arizona': 'Ariz.', 'Colorado': 'Colo.', 'Florida': 'Fla.', 'Kansas': 'Kan.', 'Kentucky': 'Ky.', 'Michigan': 'Mich.', 'Minnesota': 'Minn.', 'Montana': 'Mont.', 'Nevada': 'Nev.', 'New York': 'N.Y.', 'Virginia': 'Va.', 'Wisconsin': 'Wis.'}
    for i, r in enumerate(O):
        x, yy = L+(i//12)*(cw+gap), base+(i % 12+1)*70
        hot = r['Republican'] == 'David Flippo'
        if hot:
            d.rectangle((x-10, yy-52, x+cw+10, yy+16), fill=MARK)
        z = t(x, yy, r['Republican'], 54, 700 if hot else 500, serif=True)
        t(x+z+18, yy, ab.get(r['state'], r['state']), 44, 450, SEC)
        t(x+cw, yy, r['dollars'], 54, 700, RUST, a='r', serif=True)
        d.line((x, yy+18, x+cw, yy+18), fill=RULE, width=2)
    y = base+12*70+54
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col in (('The Republicans’ campaign arm did it, too: in Alaska it said which liberal Democrats “need to hear” about a left-wing candidate. He was in prison.', 650, INK),
                       ('The PAC’s two givers are dark money groups, so the public can’t see whose money it was. Nothing here shows that Democrats paid it.', 450, SEC),
                       ('Chapman really is a conservative, says that she’s not a spoiler, and did about as well as in 2024. “Spoiler” in the title is our word.', 450, SEC),
                       (f"Counted: all {N['lines of spending in the notices']} lines of spending by Our Heritage Matters. One line of {N['dollars marked for a Republican, a slip']} marks a Republican as supported. Yellow is ours.", 450, SEC),
                       ('Sources: The Nevada Independent; Federal Election Commission, C00963736, Oct. 20 to Nov. 3, 2026; Reason, Dec. 16, 2026.', 450, MUTE)):
        y += 74
        t(L, y, s, 56, wt, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
