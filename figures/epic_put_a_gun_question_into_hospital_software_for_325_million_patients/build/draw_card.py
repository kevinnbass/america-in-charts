"""Draws CARD.png and three previews: the gun question, the two sums, the staff slide beside the plan for the training, and what the SAFE Act does."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'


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

    M = {r['who']: int(r['dollars']) for r in table('money')}
    Q = {r['key']: r['exact words'] for r in table('quotations')}
    need('more than 325 million patients' in Q['reach'] and 'May 2026' in Q['since'] and 'ages 12 and older' in Q['age'], 'the numbers')
    need([r['words'] for r in table('the_staff_slide') if r['side'] == 'NOT'][1] == 'about gun control', 'the slide')

    need([r['words'] for r in table('the_staff_slide') if r['side'] == 'IS'][4:] == ['voluntary for patients', 'confidential (with standard exceptions of imminent harm)'], 'the other slide')
    need('On June 6, 2022' in Q['file22'] and 'registered nurse' in Q['file'] and 'six months' in Q['file'] and 'mental health treatment services' in Q['whom'], 'who can file, who is reported')
    need('shall be required to report' in Q['duty'] and 'part of the state Division of Criminal Justice Services' in Q['justice'], 'the law')

    def crop(name, x, y, width, pad=20):
        """a cut out of a document in a thin frame, width with the frame"""
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-2*pad, round(z.height*(width-2*pad)/z.width)), Image.Resampling.LANCZOS)
        y = int(y)
        d.rectangle((x, y, x+width, y+z.height+2*pad), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+z.height+2*pad-3), fill=z.getpixel((1, 1)))
        im.paste(z, (x+pad, y+pad))
        return y+z.height+2*pad

    t(L, 196, 'Epic put a gun question into hospital', 208, 600, serif=True, width=RR-L)
    x = L+t(L, 402, 'software ', 208, 600, serif=True)
    t(x, 402, 'for 325 million patients', 208, 600, RUST, serif=True, width=RR-x)
    t(L, 520, 'Epic’s software supports care for more than 325 million patients. The question is in it since May 2026. Each hospital decides if it asks.', 58, 450, SEC, width=RR-L)
    d.line((L, 566, RR, 566), fill=INK, width=4)

    t(L, 654, '1  What patients get asked at Northwell Health, the New York hospital system that made it', 66, 780, width=RR-L)
    t(L, 726, 'The head of its gun violence center, July 2, 2026. The study’s plan starts at age 12.', 50, 600, SEC, width=2300)
    low = crop('question.png', L, 758, 2300, 34)
    x = 2500
    t(x, 860, f"${M['National Institutes of Health']:,}", 200, 700, RUST, serif=True, width=RR-x)
    para(x, 938, 'awarded by the National Institutes of Health in 2020 for the study behind the question', 58, RR-x, 500, lh=1.24, serif=False)
    d.line((x, 1196, RR, 1196), fill=RULE, width=4)
    t(x, 1376, f"${M['New York State']/1e6:.1f} million", 200, 700, RUST, serif=True, width=RR-x)
    para(x, 1454, 'from New York State in 2026, to take the program to hospitals in Buffalo, Rochester and the Bronx', 58, RR-x, 500, lh=1.24, serif=False)
    y = max(low, 1640)+44
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+88, '2  The staff is told “NOT about gun control”. The plan for the training has a gun control law in it.', 66, 780, width=RR-L)
    x = 1840
    t(L, y+158, 'The slide for the staff, 2021', 50, 600, SEC)
    t(x, y+158, 'The plan for the training, 2022', 50, 600, SEC)
    a = crop('slide.png', L, y+184, 1660)
    t(L, a+62, 'The slides also say “voluntary” and “confidential”, with exceptions for “imminent harm”.', 46, 500, INK, width=1660)
    b = crop('safe_act.png', x, y+184, 1660, 24)
    para(x, b+62, '“Cannot be initiated by healthcare providers” is outdated: a law signed June 6, 2022, lets doctors and nurses who recently treated the patient file, too.', 46, 1660, 500, lh=1.26, serif=False)
    t(x, b+214, 'The SAFE Act is New York’s gun control law of 2013.', 72, 650, RUST, width=1660)
    t(x, b+316, 'An Extreme Risk Protection Order is a red flag order.', 72, 650, RUST, width=1660)
    y = max(a+84, b+336)+30
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+88, '3  The SAFE Act: those who give mental health treatment must report patients they judge likely to do serious harm', 66, 780, width=RR-L)
    t(L, y+158, 'New York Mental Hygiene Law, section 9.46', 50, 600, SEC)
    a = crop('law.png', L, y+184, 2020, 30)
    x = 2190
    b = para(x, y+236, 'If a local official agrees, the name goes to the state’s Division of Criminal Justice Services. The name may be used for one thing, guns and gun licenses.', 64, RR-x, 500, lh=1.26, serif=False)
    d.line((x, b-20, RR, b-20), fill=RULE, width=4)
    b = para(x, b+84, 'An office inside that same division pays the $1.5 million.', 88, RR-x, 680, RUST, lh=1.2, serif=False)
    b = para(x, b+34, 'A yes to the gun question alone is no reason to report anybody.', 88, RR-x, 680, INK, lh=1.2, serif=False)
    y = max(a, b-50)+36
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('You may refuse to answer. 325 million is how many patients Epic’s software supports care for, not how many are asked. A gun lock can save a life, and the plan hands them out.', SEC),
                 ('The plan has the SAFE Act for mental health concerns with “imminent risk of harm”. It says what the training “will include”.', SEC),
                 ('FIMP: Firearm Injury and Mortality Prevention. Sources: Chief Healthcare Executive; Implementation Science Communications; Injury Prevention; NIH; New York’s law and governor.', MUTE)):
        y += 62
        t(L, y, s, 46, 450, c, width=RR-L)
    need(y+50 <= H, 'too tall: '+str(y))
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
