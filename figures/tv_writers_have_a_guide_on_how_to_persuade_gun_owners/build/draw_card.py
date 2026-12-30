"""Draws CARD.png and three previews: two tips out of a guide for TV writers, what its center measured in gun owners, three more tips, and how far it reaches."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'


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


def curly(s):
    return s.replace("'", '\u2019')


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    Q = table('quotations')

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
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

    def crop(name, x, y, right):
        y = int(y)
        with Image.open(ROOT/'build/crops'/(name+'.png')) as z:
            z = z.convert('RGB')
            k = (right-x-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill=z.getpixel((z.width-2, 2)))
        im.paste(z, (x+23, y+20))
        return y+h

    def one(words):
        """a passage of the card must stand in the table of quotations"""
        need(any(words in r['exact words'] for r in Q), 'not in the table: '+words)
        return curly(words)

    grant = next(r for r in Q if r['about'] == 'the money')
    dollars = int(grant['place'].split()[2])
    t(L, 200, 'TV writers have a guide', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'on how to persuade gun owners', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 526, '“Trigger Warning”, University of Southern California, 2023. Made with the gun control group Brady.', 64, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    t(L, 664, '1  Two tips on gun owners, cut out of page 7', 66, 780)
    y = crop('persuade', L, 706, RR)+26
    low = crop('values', L, y, 2330)
    x = 2410
    z = t(x, y+168, f'${dollars:,}', 200, 700, serif=True, width=RR-x)
    para(x, y+252, 'from the gun control group Everytown to the center behind the guide, in 2020. The money was for its research arm, which ran the test below.', 60, RR-x, 480, SEC, lh=1.24, serif=False)
    y = low+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  The center measured when people feel manipulated. Gun owners felt it more.', 66, 780, width=RR-L)
    y = crop('feeling', L, y+130, RR)+26
    low = crop('owners', L, y, 2530)
    x = 2610
    need('3,358 American adults' in ' '.join(r['exact words'] for r in Q) and '49% in our sample' in ' '.join(r['exact words'] for r in Q), 'the test')
    t(x, y+146, '3,358', 170, 700, serif=True)
    para(x, y+226, 'Americans saw a clip from a hospital series. 49% had a gun in the house.', 60, RR-x, 480, SEC, lh=1.24, serif=False)
    y = low+40
    d.line((L, y, RR, y), fill=INK, width=4)
    x2, w1 = 1880, 1620
    t(L, y+92, '3  Three more tips, page 10', 66, 780)
    t(x2, y+92, '4  How far it reaches', 66, 780)
    a = b = y+180
    for head, s, m in (('The safe', 'Show how quickly guns can be accessed from safe storage in an emergency.', 'how quickly guns can be accessed'),
                       ('The careless', 'consider consequences for the characters not interested in safety.', 'consequences for the characters'),
                       ('The mass shooting', 'consider drawing a clear connection to unsafe storage or insufficient gun laws.', 'insufficient gun laws.”')):
        t(L, a, head, 60, 800, RUST)
        a = para(L, a+76, '“'+one(s)+'”', 66, w1, 480, lh=1.2, mark=m)+22
    one('over 2,600 aired storylines')
    one('about 300 leading writers, directors and producers signed')
    for big, s in (('2,600+', 'storylines that aired had help from the center’s office for TV writers, on all kinds of subjects.'),
                   ('300', 'or so writers, directors and producers had signed Brady’s pledge for gun safety on screen.'),
                   ('2020', 'In October, members of the Television Academy were invited to an evening led by Everytown.')):
        t(x2, b+50, big, 112, 700, serif=True)
        b = max(para(x2+400, b, s, 56, w1-400, 480, SEC, lh=1.24, serif=False), b+130)+40
    y = max(a, b)-60
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Both documents want fewer gun deaths. Most of the tips on page 10 are about locking guns up. The feeling was generally “fairly low”, though gun owners had more of it.', SEC),
                   ('In the test, the policies that gained support were rules for schools, above all on shooting drills. The $50,000 is listed for the center’s research arm, not for the guide.', SEC),
                   ('Sources: “Trigger Warning”, 2023; “Shooting Straight”, 2022; Everytown Support Fund, tax return for 2020; USC; Television Academy. Marks are ours.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size, round(p.height/p.width, 3))
