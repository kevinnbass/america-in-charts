"""Draws CARD.png and three previews: a government award for "firearm retirement", the word that was turned down, the lines for the family, and who was interviewed."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#d5cfc1', '#b23a14', '#f6df8e'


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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if m and words[i:i+len(m)] == m]
        need(not m or len(hits) == 1, 'mark: '+mark)
        a, b = (hits[0], hits[0]+len(m)) if m else (-1, -1)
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

    def crop(name, y, width=None, pad=26):
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
        k = min((RR-L-2*pad)/z.width, (width or 9999)/z.width)
        z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        y, h = int(y), z.height+2*pad
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (L+pad, y+pad))
        return y+h

    def head(y, n, s):
        d.line((L, y, RR, y), fill=INK, width=4)
        t(L, y+92, f'{n}  {s}', 72, 780, width=RR-L)
        return y+128

    q = {r['key']: r['exact words'] for r in table('quotations')}
    aw = {r['what']: r['value'] for r in table('the_award')}
    V = [(r['political stance'], int(r['people'])) for r in table('the_13_interviewed')]
    need(sum(n for _, n in V) == 13 and '104 total' in q['people asked'], 'people')

    t(L, 214, 'The government funded “firearm retirement”', 220, 600, serif=True, width=RR-L)
    t(L, 424, 'for gun owners 65 and older', 206, 600, RUST, serif=True)
    t(L, 546, 'The National Institutes of Health awarded it to the University of Colorado in September 2020.', 66, 450, SEC, width=RR-L)

    y = head(602, 1, 'The project, in its own words')
    y = crop('title', y)+22
    y = crop('plan', y)
    y += 22
    z = t(L, y+206, aw['awarded'], 230, 700, RUST, serif=True)
    x = L+z+60
    t(x, y+116, 'awarded for one year of work. The people it is about:', 60, 520, SEC, width=RR-x)
    need('older (≥65 years) adults who own firearms' == q['age'], 'age')
    t(x, y+200, '“older (≥65 years) adults who own firearms”', 76, 520, serif=True, width=RR-x)

    y = head(y+264, 2, 'Gun owners turned down the word, and the program got a new one')
    y = crop('word', y)
    cols = [(L, 'September 2020', '“Firearm Retirement”', 'The title of the award', RUST),
            (1270, 'November 2020 to May 2021', '“not an acceptable term”', '104 people asked: owners, families, others', INK),
            (2540, 'Since 2022', '“Firearm Life Plan”', 'Almost 16,000 users, the university says', RUST)]
    need('not an acceptable term' in q['word'] and 'Firearm Life Plan' in q['website'] and 'Almost 16,000' in q['users'], 'steps')
    y += 60
    d.line((L+14, y, cols[2][0]+14, y), fill=INK, width=5)
    for i, (x, when, big, small, col) in enumerate(cols):
        d.ellipse((x, y-15, x+30, y+15), fill=col)
        w = (cols[i+1][0] if i < 2 else RR)-x-(60 if i < 2 else 0)
        t(x, y+78, when, 52, 600, SEC, width=w)
        t(x, y+166, big, 94, 650, col, serif=True, width=w)
        para(x, y+236, small, 52, w, 480, SEC, 1.22, serif=False)

    y = head(y+290, 3, 'The Firearm Life Plan has lines for your family to say to you')
    y = crop('family', y)
    need('for family members' in {r['key']: r['place'] for r in table('quotations')}['family'], 'family')
    t(L, y+76, 'Its form for each gun: where it is, who gets it, and the code to the safe. You keep the form.', 60, 520, SEC, width=RR-L)
    y += 86

    y = head(y+40, 4, 'With the same grant, 13 doctors, psychologists and social workers were interviewed')
    top = y
    t(L, y+50, 'Their politics', 52, 600, SEC)
    for i, (name, n) in enumerate(V):
        yy = y+136+i*92
        t(L, yy, name.replace("don't", 'don’t'), 58, 560)
        for k in range(n):
            d.ellipse((L+650+k*76, yy-50, L+650+k*76+58, yy+8), fill=SEC)
        t(L+650+n*76+18, yy, str(n), 66, 780)
    x = 1840
    t(x, top+50, 'One of them, on how to bring up your guns', 52, 600, SEC, width=RR-x)
    s = '“they may have grandchildren around as well. So, that’s a really easy way of broaching the topic.”'
    need(s.strip('“”') in q['grandchildren'], 'grandchildren')
    e = para(x, top+140, s, 73, RR-x, 500, lh=1.24, mark='a really easy way of broaching the topic.”')
    need('The “grandchildren conversation”' in q['conversation'], 'conversation')
    t(x, e+6, 'The study calls it the “grandchildren conversation”.', 52, 520, SEC, width=RR-x)

    y = top+136+3*92+56
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 6
    for s, col in (('It is voluntary, and the toolkit says that age alone is no reason to give up your guns. You can sell them or give them away as you like.', SEC),
                   ('The aim is fewer gun injuries and deaths, suicide among them. Some gun owners liked the word “retiring”. An award is not yet a payment.', SEC),
                   ('Sources: NIH project 3R01AG059613-02S1; The Gerontologist, 2022; Firearm Life Plan Toolkit, page 4; J. Am. Geriatr. Soc., 2022; KFF Health News, 2026.', MUTE)):
        y += 68
        t(L, y, s, 54, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
