"""Draws CARD.png and three previews: the sentence on "vaccinated-only" sections, the nine places and the questions of September 2021, out of the health department's own forms."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, YELLOW, SKY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#f6df8e', '#cfddee'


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

    def para(x, y, s, size, width, mark, tint=YELLOW, lh=1.2, w=520):
        """words in lines no wider than width; the words of mark stand on a tint"""
        q, f, lines, line = s.split(), font(size, w, True), [], []
        m = mark.split()
        hits = [i for i in range(len(q)) if m and q[i:i+len(m)] == m]
        need(len(hits) == (1 if m else 0), 'mark: '+mark)
        on = range(hits[0], hits[0]+len(m)) if hits else ()
        for i in range(len(q)):
            if line and d.textlength(' '.join(q[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            k = [i for i in line if i in on]
            if k:
                x1 = x+d.textlength(' '.join(q[line[0]:k[0]])+(' ' if k[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(q[line[0]:k[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.84, x2+8, y+size*.27), fill=tint)
            d.text((x, y), ' '.join(q[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh
        return y-size*lh

    def crop(name, x, y, width, pad=22, edge='#bdb6a6'):
        x, y = int(x), int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill=edge)
        d.rectangle((x+3, y+3, x+width-3, y+z.height+2*pad-3), fill='white')
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    P, O = table('the_places_on_three_forms'), table('three_orders_to_fors_marsh')
    nine = [r for r in P if r['June 2021'] == 'yes' and not r['words of the June form'].startswith('None')]
    none = [r for r in P if r['words of the June form'].startswith('None')]
    need(len(nine) == 9 and len(none) == 1 and all(r['July 2021'] == 'yes' and r['August 2021'].startswith('yes') for r in nine+none), 'the places')
    money = sum(round(float(r['obligated in dollars'])*100) for r in O)
    need(len(O) == 3, 'three orders')

    t(L, 196, 'Biden’s health department asked Americans', 206, 600, serif=True, width=RR-L)
    t(L, 398, 'about “vaccinated-only” sections', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 510, 'From its weekly COVID poll, planned for about 1,000 people a week. The poll belonged to an ad campaign.', 62, 450, SEC, width=RR-L)
    d.line((L, 556, RR, 556), fill=INK, width=4)

    w1, x2 = 2480, 2660
    t(L, 648, '1  June 2021: is this fair?', 70, 780)
    y = crop('ask.png', L, 684, w1, 26)
    y = crop('sections.png', L, y+16, w1, 34)
    z = 770
    t(x2-6, z, f'${money//10**8} million', 176, 700, serif=True, width=RR-x2+6)
    for k, s in enumerate(('obligated for the whole ad', 'campaign, We Can Do This,', 'to one firm, Fors Marsh')):
        t(x2, z+76+k*60, s, 52, 550, SEC, width=RR-x2)
    d.line((x2, z+230, RR, z+230), fill=RULE, width=3)
    t(x2, z+294, 'The poll’s answers were to', 52, 550, SEC, width=RR-x2)
    need(any('It will also inform changes in messaging strategies' in q['exact words'] for q in table('quotations')), 'the purpose')
    para(x2, z+368, '“inform changes in messaging strategies”', 68, RR-x2, '', lh=1.1, w=600)
    d.line((x2, y-216, RR, y-216), fill=RULE, width=3)
    t(x2, y-154, 'At the foot of the form’s first page', 48, 550, SEC, width=RR-x2)
    crop('internal.png', x2, y-128, RR-x2, 14)

    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  The nine places on the June form. The poll asked again in July and in August.', 70, 780, width=RR-L)
    y = crop('question.png', L, y+124, RR-L, 26)+16
    marks = {'2': 'indoor dining at restaurants', '5': 'traveling domestically on an airplane,', '6': 'K-12 schools'}
    w, gap = 1080, 80
    for k in range(3):
        low = y
        for j in range(3):
            r = nine[k*3+j]
            x = L+j*(w+gap)
            t(x, y+84, r['number'], 92, 700, RUST, serif=True)
            low = max(low, para(x+84, y+80, r['words of the June form'], 64, w-84, marks.get(r['number'], ''), lh=1.14))
        y = low+34
        d.line((L, y, RR, y), fill=RULE, width=3)
    need(none[0]['words of the June form'].startswith('None of the above, I do not think'), 'none of the above')
    t(L, y+82, 'Or', 64, 700, BLUE)
    y = para(L+104, y+82, none[0]['words of the June form'], 60, RR-L-104, 'None of the above,', SKY)

    y += 58
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '3  By September it asked who is to blame', 70, 780, width=RR-L)
    X, w, top = (L, L+1107+40, RR-1107), 1107, y+122

    def item(k, y, head, name, c=RUST):
        t(X[k], y+54, head, 46, 700, c, width=w)
        return crop(name, X[k], y+76, w)

    a = item(0, top, 'September. Agree or disagree?', 'blame.png')
    a = crop('variants.png', X[0], a+18, w)
    b = item(1, top, 'September, for people who’d had the shot', 'empathize.png')
    b = item(1, b+22, 'Form of July 29. Support or oppose?', 'gatherings.png')
    c = item(2, top, 'The other side was on the forms, too', 'choice.png', BLUE)
    c = crop('unconstitutional.png', X[2], c+18, w)
    for k, s in enumerate(('The yellow and blue marks are ours.', 'The red type is the form’s.')):
        t(X[2], c+74+k*60, s, 48, 500, MUTE, width=w)
    y = max(a, b, c+150)+44

    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('Asking isn’t proposing. The June form says: “Some businesses, states, and cities are requiring that people get a COVID-19 vaccine”.', INK),
                 ('The White House had ruled out a federal passport on April 6, 2021: no system “that requires Americans to carry a credential”.', INK),
                 ('The White House budget office on this poll: “Data collected will not be used to inform policymaking.” The forms carry no answers.', SEC),
                 ('The $911 million is an obligation, not a payment and not the price of the poll. The first order is of August 2020, before Biden took office.', SEC),
                 ('Sources: White House budget office, file 0990-0476, reginfo.gov; USAspending.gov. Every document with its address on the page.', MUTE)):
        y += 68
        t(L, y, s, 52, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+54)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
