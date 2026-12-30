"""Draws CARD.png and three previews from the tables and the cut-out passages: Indivisible's words on splitting the right, and its money."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST, RULE, EDGE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#e1dcd0', '#bdb6a6', '#f6df8e'
T1, T2 = 'Indivisible asked for money to drive', 'a wedge in the MAGA movement'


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
    said = ' '.join(r['exact words'] for r in table('quotations'))
    M = {(r['what'].split(' ')[0], r['year']): int(r['dollars']) for r in table('money')}

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def quote(x, y, words, mark, size, width, lh=1.26):
        """a quotation out of the table, in lines no wider than width, the words of mark on yellow"""
        need(words in said and mark in words, 'not in the table: '+words)
        f, z, m = font(size, 500, True), ('“'+words+'”').replace("'", '’').split(' '), mark.split(' ')
        bare = [q.strip('“”.,') for q in z]
        a = next(i for i in range(len(z)) if bare[i:i+len(m)] == m)
        lines, line = [], []
        for i in range(len(z)):
            if line and d.textlength(' '.join(z[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < a+len(m)]
            if on:
                x1 = x+d.textlength(' '.join(z[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(z[line[0]:on[-1]+1]).rstrip('.,'), font=f)
                d.rectangle((x1-6, y-size*.80, x2+6, y+size*.27), fill=MARK)
            d.text((x, y), ' '.join(z[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh
        return round(y-size*lh)

    def crop(name, x, y, right, pad=40):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        k = (right-x-2*pad)/z.width
        z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, right, y+h), fill=EDGE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill=z.getpixel((0, 0)))
        im.paste(z, (x+pad, y+pad))
        return y+h

    size = 240
    while max(d.textlength(s, font=font(size, 600, True)) for s in (T1, T2)) > RR-L:
        size -= 1
    t(L, 206, T1, size, 600, serif=True)
    t(L, 420, T2, size, 600, RUST, serif=True)
    t(L, 530, f"One of the groups that organized the No Kings protests. It got ${M['contributions', '2025']/1e6:.1f} million in gifts in 2025.", 66, 450, SEC, width=RR-L)
    d.line((L, 578, RR, 578), fill=INK, width=4)

    t(L, 676, '1  What it wrote to its list', 72, 780)
    t(RR, 676, 'Email, July 2025', 56, 500, SEC, 'r')
    y = crop('email', L, 716, RR)
    t(L, y+86, 'Then it asked for donations', 62, 750)
    x2 = 2390
    t(x2-60, y+86, 'Next newsletter, July 2025', 56, 500, SEC, 'r')
    y0 = y+122
    y = crop('newsletter', L, y0, x2-60)
    t(x2, y0-36, 'What it got', 62, 750)
    t(x2, y0+152, f"${M['contributions', '2025']/1e6:.1f} million", 200, 700, RUST, serif=True, width=RR-x2)
    for i, s in enumerate(('in gifts in 2025, for all its work,', f"up from ${M['contributions', '2024']/1e6:.1f} million in 2024.", f"It spent ${M['spent', '2025']/1e6:.1f} million on advertising.")):
        t(x2, y0+242+i*72, s, 54, 500, SEC, width=RR-x2)
    y = max(y, y0+242+2*72)+56
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '2  It’s in its guides, too', 72, 780)
    y += 146
    for when, what, words, mark in (('2022', 'Advice to Democrats in Congress', 'unite the Democratic caucus, but divide Republicans on issues we know are popular with the public', 'divide Republicans'),
                                    ('2024', 'Written after the election', 'If we organize to push back on them, we can fracture their coalition and build our own.', 'fracture their coalition')):
        t(L, y+92, when, 104, 700, RUST, serif=True)
        t(L, y+168, what, 54, 500, SEC, width=960)
        y = max(y+168, quote(1130, y+88, words, mark, 90, RR-1130))+56
        d.line((L, y, RR, y), fill=RULE, width=3)
        y += 14
    t(L, y+92, '2026', 104, 700, RUST, serif=True)
    t(L+330, y+92, 'What it says it needs, in its plan for 2027 and 2028, published December 11', 56, 500, SEC, width=RR-L-330)
    y = crop('guide', L, y+136, RR)+60
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+98, '3  And when it fears the same from the other side', 72, 780)
    t(RR, y+98, 'Its 2024 guide', 56, 500, SEC, 'r')
    y = quote(L, y+222, 'MAGA will seek to divide and conquer us, isolating us one by one in an attempt to fracture our resolve.', 'divide and conquer us', 100, RR-L)+70
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The email’s first aim is the truth, and the newsletter names two more aims. Both parties try to split the other side’s voters.', SEC),
                 ('The tax return gives no sum for this campaign. Indivisible says its largest single source of money is grassroots donations.', SEC),
                 ('Sources: Indivisible’s emails, guides and tax returns, read Dec. 30, 2026. The marks are ours.', MUTE)):
        y += 72
        t(L, y, s, 54, 450, c, width=RR-L)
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
