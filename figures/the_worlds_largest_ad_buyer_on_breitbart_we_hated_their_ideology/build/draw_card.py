"""Draws CARD.png and the previews: GroupM's e-mail on Breitbart, the example given a month later, the no-ads list, and the answers in Congress."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#d8d2c4', '#b23a14', '#f6df8e'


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
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.2, serif=True):
        line, f = '', font(size, w, serif)
        for z in s.split()+[None]:
            if z is None or (line and d.textlength(line+' '+z, font=f) > width):
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, z
            else:
                line = (line+' '+z).strip()
        return y

    def crop(name, x, y, right=RR):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        h = z.height+44
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill='white')
        im.paste(z, (x+30, y+22))
        return y+h

    def head(y, s):
        d.line((L, y, RR, y), fill=INK, width=4)
        t(L, y+88, s, 70, 780, width=RR-L)
        return y+122

    Q = [r['exact words'] for r in table('quotations')]

    def said(start):
        hit = [q for q in Q if start in q]
        need(len(hit) == 1, 'the words: '+start)
        return hit[0].replace("'", '’')

    t(L, 200, 'The world’s largest ad buyer on Breitbart:', 206, 600, serif=True, width=RR-L)
    t(L, 412, '“we hated their ideology”', 206, 600, RUST, serif=True)
    t(L, 522, 'A month later, says a government complaint, Breitbart was an example for a wider definition of “misinformation”.', 58, 450, SEC, width=RR-L)

    y = head(568, '1  October 2021: GroupM’s boss for brand safety writes to the head of the ad alliance GARM')
    top = y
    y = crop('hated.png', L, y, L+2410)
    x = L+2410+70
    need('more than $60 billion' in said('$60 billion'), 'the sum')
    t(x, top+66, 'GroupM places more than', 60, 600, SEC, width=RR-x)
    t(x, top+262, '$60 billion', 210, 700, RUST, serif=True, width=RR-x)
    t(x, top+350, 'of advertising a year (2024).', 60, 600, SEC, width=RR-x)
    para(x, top+462, 'GARM: big brands and ad agencies that set common rules', 54, RR-x, 500, MUTE, 1.25, False)
    t(L, y+66, 'The same sentence in its place, with what stands before and after it:', 52, 600, SEC)
    y = crop('passage.png', L, y+90)

    y = head(y+48, '2  November 2021: Breitbart is “an example given” for changing the definition')
    y = crop('example.png', L, y)
    t(L, y+72, 'The reason, by the complaint: “'+said('to ensure that')+'”.', 60, 700, RUST, width=RR-L)
    t(L, y+146, 'Cut from the government’s complaint of April 2026. In the picture, only the words in quotation marks are the GARM leader’s.', 52, 500, SEC, width=RR-L)
    y += 82

    y = head(y+108, '3  June 2022: “Misinformation” is new on the no-ads list')
    y = crop('floor.png', L, y)
    t(L, y+66, 'All twelve entries, names shortened:', 50, 600, SEC)
    y += 74
    C = table('no_ads_list')
    need(len(C) == 12 and C[-1]['short on the card'] == 'Misinformation', 'the list')
    xs, rows = (L, L+850, L+1640, L+2560), 3
    for i, r in enumerate(C):
        a, b = xs[i//rows], y+84+(i % rows)*80
        s = r['short on the card']
        if s == 'Misinformation':
            z = d.textlength(s, font=font(62, 800))
            d.rectangle((a-12, b-58, a+z+12, b+18), fill=MARK)
            t(a, b, s, 62, 800)
        else:
            t(a, b, s, 58, 480, SEC)
    y += 84+2*80
    defi = said('Misinformation is defined')
    need('verifiably false or willfully misleading content' in defi, 'the definition')
    y = para(L, y+118, '“'+defi+'”', 66, RR-L, 500, INK, 1.2)-66*1.2

    y = head(y+50, '4  July 2024: Congress asks GroupM’s chief executive')
    x2, w1 = 1840, 1640
    t(L, y+52, 'On the line about ideology', 50, 600, SEC)
    a = para(L, y+130, '“'+said('individual viewpoint')+'”', 60, w1, 500, INK, 1.16)
    t(L, a+28, 'On the exclusion list, the websites clients can’t advertise on', 50, 600, SEC, width=w1)
    both = 'There are sites on both sides of it that are represented.'
    need(both in said('both sides'), 'both sides')
    a = para(L, a+106, '“'+both+'”', 60, w1, 500, INK, 1.16)
    t(x2, y+52, 'A congressman asks', 50, 600, SEC)
    b = para(x2, y+130, '“'+said('What liberal sites')+'”', 60, w1, 500, INK, 1.16)
    t(x2, b+28, 'The answer', 50, 600, SEC)
    b = para(x2, b+142, '“'+said('I am not aware')+'”', 104, 1330, 650, RUST, 1.06)
    y = max(a, b)-46

    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('Against a big reading: the e-mail itself says that opinion was no ground to block Breitbart, and that “blatant misinformation” came later.', INK),
                 ('No document here shows that the e-mail caused the rule. The message of November 2021 stands only in the complaint. GroupM admits nothing.', SEC),
                 ('The exclusion list isn’t among the released papers, so its two sides aren’t counted. By a House report the definition was developed with the European Union.', SEC),
                 ('Sources: GARM’s e-mails and list, House Judiciary Committee, pages 6 and 67. FTC and eight states v. Dentsu, GroupM and Publicis, page 23. Hearing of July 10, 2024.', MUTE)):
        y += 66
        t(L, y, s, 50, 480, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
