"""Draws CARD.png and three previews: the pyramid of the class, the words at its bottom, the four groups and the slide on Mar-a-Lago."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#e1dcd0', '#b23a14', '#bdb6a6'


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
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return size

    def wrap(s, size, w, width):
        out = ['']
        for word in s.split(' '):
            new = (out[-1]+' '+word).strip()
            if d.textlength(new, font=font(size, w)) > width:
                out.append(word)
            else:
                out[-1] = new
        return out

    def crop(name, x, y, right, pad):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (right-x-2*pad-6)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad+6
        d.rectangle((x, y, right, y+h), fill=PALE)
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='white')
        im.paste(z, (x+3+pad, y+3+pad))
        return y+h

    said = ' '.join(r['exact words'] for r in table('quotations')).replace("'", '’')
    n = {r['what']: int(r['count']) for r in table('what_was_counted')}
    reports = next(r['exact words'] for r in table('quotations') if r['what'] == 'reports in 2023').split('filed ')[1].split(' SARs')[0]

    t(L, 200, 'A terrorism class for bankers put', 224, 600, serif=True, width=RR-L)
    t(L, 424, 'peaceful voters on its pyramid', 224, 600, RUST, serif=True, width=RR-L)
    t(L, 552, f'The American Bankers Association held the class online on September 28, 2022. It had {n["slides"]} slides.', 66, 450, SEC, width=RR-L)
    d.line((L, 598, RR, 598), fill=INK, width=4)
    t(L, 694, '1  Terrorists at the top, people who vote at the bottom', 78, 780)
    x2 = 2190
    t(L, 774, 'The pyramid, cut out of slide 17', 54, 550, SEC)
    t(x2, 774, 'The words beside “Sympathizers”, enlarged', 54, 550, SEC, width=RR-x2)
    low = crop('pyramid.png', L, 802, x2-70, 20)
    y = crop('voters.png', x2, 802, RR, 6)
    t(x2, y+196, reports, 200, 700, RUST, serif=True, width=RR-x2)
    for i, s in enumerate(('reports on suspicious activity went to the', 'Treasury in fiscal 2023. Banks aren’t allowed', 'to tell a customer that they filed one.')):
        t(x2, y+278+i*66, s, 56, 500, SEC, width=RR-x2)
    y = max(low, y+278+2*66)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+98, '2  Even for the legal groups, the class listed warning signs', 78, 780, width=RR-L)
    y += 190
    cols = (L, 600, 1930, 3030)
    for x, s in zip(cols, ('Group', 'Who they are, slide 17', 'Warning signs, slide 20', 'Slide 20 says')):
        t(x, y, s, 50, 550, MUTE)
    y += 28
    for r in table('the_four_groups'):
        name, who, one, two, law = r.values()
        hot = name == 'Sympathizers'
        A = wrap('“'+who+'”', 52, 600 if hot else 480, 1250)
        B = [s for k in (one, two) if k for s in wrap('“'+k+'”', 52, 600 if hot else 480, 1030)]
        h = 46+68*max(len(A), len(B))
        d.rectangle((L, y, RR, y+h), fill='#f9e3d8' if hot else PAPER)
        d.line((L, y, RR, y), fill=RULE, width=3)
        c = RUST if hot else INK
        t(cols[0]+(16 if hot else 0), y+74, name, 74, 700, c, serif=True, width=cols[1]-cols[0]-50)
        for x, lines in ((cols[1], A), (cols[2], B)):
            for i, s in enumerate(lines):
                t(x, y+68+i*68, s, 52, 600 if hot else 480, INK)
        for i, s in enumerate(wrap('“'+law+'”', 58, 750, RR-cols[3]-10)):
            t(cols[3], y+68+i*70, s, 58, 750, c)
        y += h
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    weeks = n['days from the search of Mar-a-Lago to the class']//7
    need(weeks == 7, 'seven weeks')
    t(L, y+98, '3  Seven weeks after the search of Mar-a-Lago, the class called it a “trigger event”', 78, 780, width=RR-L)
    y = crop('maralago.png', L, y+138, RR, 14)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    foot = (('Slide 21 says: “Banks don’t want to interfere with customer’s First Amendment rights”. Slide 9, on the FBI: “We cannot investigate First', SEC),
            ('Amendment protected speech”. The slides give the opinions as the speakers’ and list extremists of many kinds. No slide says to report voters.', SEC),
            (f'The {reports} are all reports on suspicious activity of that fiscal year, whatever the subject. No slide says who drew the pyramid.', SEC),
            ('Sources: the 23 slides, pages 558 to 580 of the appendix printed by the House Judiciary Committee; its report of December 6, 2024, pages 3 and 23.', MUTE))
    for part in ' '.join(s for s, _ in foot).split('“')[1:]:
        need(part.split('”')[0] in said, 'not among the quotations: '+part)
    size = min(next(z for z in range(50, 40, -1) if d.textlength(s, font=font(z, 450)) <= RR-L) for s, _ in foot)
    for s, c in foot:
        y += 68
        t(L, y, s, size, 450, c)
    return im.crop((0, 0, W, int(y+58)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
