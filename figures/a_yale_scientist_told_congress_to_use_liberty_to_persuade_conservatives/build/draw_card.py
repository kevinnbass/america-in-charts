"""Draws CARD.png and three previews: two lines of a testimony, two lines of a guide, the list of payers, and four kinds of ads in the Philippines."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RUST, GRAY, MARK = '#faf9f5', '#141413', '#4a4843', '#6b675e', '#b23a14', '#a59f92', '#f6d9cd'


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.22, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on a tint"""
        ws, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(ws)) if ws[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, _ in enumerate(ws):
            if line and d.textlength(' '.join(ws[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(ws[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(ws[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.84, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(ws[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, pad=20):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        x2, y2 = x+z.width+2*pad+6, y+z.height+2*pad+6
        d.rectangle((x, y, x2, y2), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x2-3, y2-3), fill=z.getpixel((1, 1)))
        im.paste(z, (x+pad+3, y+pad+3))
        return x2, y2

    said = {r['exact words'] for r in table('quotations')}

    def quoted(s):
        need(any(s in q for q in said), 'no such quotation: '+s)
        return s.replace("'", '\u2019')

    t(L, 200, 'Yale scientist to Congress: use “liberty”', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'to persuade conservatives on the shot', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'Written testimony of Yale’s head of global health to a House subcommittee, May 26, 2021. The shot is the one for COVID-19.', 58, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)

    t(L, 672, '1  Two lines cut out of the testimony', 76, 780)
    t(L, 758, 'The people', 54, 600, SEC)
    _, y = crop('who.png', L, 782)
    t(L, y+76, 'The way to persuade them', 54, 600, SEC)
    _, y = crop('liberty.png', L, y+100)
    y += 40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+96, '2  Yale and UNICEF already had lines for it in a guide', 76, 780, width=RR-L)
    y += 130
    x2, y2 = crop('guide.png', L, y)
    with Image.open(ROOT/'build/crops/cover.png') as z:
        z = z.convert('RGB')
        k = (y2-y)/z.height
        z = z.resize((RR-x2-60, round(z.height*(RR-x2-60)/z.width)), Image.Resampling.LANCZOS)
        im.paste(z.crop((0, (z.height-(y2-y))//2, z.width, (z.height-(y2-y))//2+y2-y)) if z.height >= y2-y else z.resize((z.width, y2-y)), (x2+60, y))
    y = y2+40
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+96, '3  Among the payers of the research: the CDC, the Gates Foundation, Facebook', 76, 780, width=RR-L)
    t(L, y+172, 'The scientist’s list of payers, at the end of the testimony', 54, 600, SEC)
    _, y = crop('payers.png', L, y+194)
    t(L, y+76, 'Two months later Yale, UNICEF and Facebook ran the ads in panel 4.', 60, 650, INK)
    y += 110
    d.line((L, y, RR, y), fill=INK, width=4)

    t(L, y+96, '4  Two months after the hearing: “liberty” ads in the Philippines', 76, 780, width=RR-L)
    y += 164
    top = y
    A = table('the_ads_in_the_philippines')
    key = 'vaccinating children is important'
    A = sorted(A, key=lambda r: -float(r[key].strip('+*')))
    t(L, y+12, 'People who got the ad called vaccinating children important', 54, 600, SEC)
    t(L, y+78, 'more often than people who didn’t, in percentage points', 54, 600, SEC)
    y += 118
    x0, unit = 1330, 330
    for r in A:
        v, hot = float(r[key].strip('+*')), r['kind of ad'] == 'Liberty'
        name = {'Stories of health workers and parents': 'Health workers’ and parents’ stories'}.get(r['kind of ad'], r['kind of ad'])
        c = RUST if hot else INK
        t(L, y+62, name, 62, 800 if hot else 560, c, width=x0-L-40)
        t(L, y+112, 'in '+r['language'], 44, 480, MUTE)
        d.rectangle((x0, y+20, x0+v*unit, y+104), fill=RUST if hot else GRAY)
        t(x0+v*unit+22, y+86, f'+{v:.1f}', 68, 800 if hot else 650, c)
        y += 132
    x = 2480
    big = quoted('17.9 million')
    t(x, top+150, big, 190, 650, INK, serif=True, width=RR-x)
    e = para(x, top+250, 'people reached by all four kinds of ads together, liberty and three others', 60, RR-x, 520, SEC, serif=False)
    para(x, e+50, 'Yale, UNICEF and Facebook’s company Meta tested the ads in July and August 2021. They were about children’s routine shots, not COVID-19.', 60, RR-x, 450, SEC, serif=False)
    y += 34
    half = 1640
    t(L, y+50, 'What the liberty ads were to show', 54, 600, SEC)
    t(1860, y+50, 'What the law there is called', 54, 600, SEC)
    a = para(L, y+140, '“'+quoted('parents are free to have their children vaccinated and this is ultimately their choice')+'”', 80, half, 520, mark='ultimately their choice”')
    b = para(1860, y+140, '“'+quoted('Mandatory Infants and Children Health Immunization Act of 2011')+'”', 80, half, 520, mark='“Mandatory')
    y = max(a, b)-42
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('Against it: this was open advice, and it also counts on doctors and support from both parties. Vaccines protect children.', SEC),
                 ('The guide speaks of hesitant parents, not of conservatives, and liberty is only one of the values in it. The ads weren’t', SEC),
                 ('for conservatives either: they were aimed at people in the Philippines aged 18 to 55.', SEC),
                 ('Sources: docs.house.gov; the guide of December 2020, page 6; UNICEF Philippines; Republic Act 10152. The marks are ours.', MUTE)):
        y += 76
        t(L, y, s, 61 if c == SEC else 54, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+46)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
