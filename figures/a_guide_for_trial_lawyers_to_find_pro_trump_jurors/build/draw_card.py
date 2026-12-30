"""Draws CARD.png and three previews: a guide for trial lawyers to finding conservative jurors, its slides, and a count of the magazine's 32 articles on juries."""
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

    S = {r['about']: r for r in table('slides')}
    A = table('the_32_articles')
    right = [r for r in A if r['title names jurors by politics'] == 'conservative jurors']
    left = [r for r in A if r['title names jurors by politics'] == 'liberal jurors']
    need((len(A), len(right), len(left)) == (32, 1, 0), 'the count')
    Q = [r['words'] for r in table('quotations')]
    need('$100.00' in Q and 'On Demand Program: 68 Minutes' in Q and 'Weaponize Trump-y words' in Q, 'the class')

    def crop(name, x, y, width, pad=24, h=0):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        k = (width-2*pad)/z.width
        z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = h or z.height+2*pad
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+pad, y+(h-z.height)//2))
        return y+h

    t(L, 196, 'A guide for trial lawyers:', 196, 600, serif=True)
    t(L, 382, '“This question will identify your pro-Trump jurors”', 196, 600, RUST, serif=True, width=RR-L)
    t(L, 480, 'Printed in Advocate, the magazine of the trial lawyers’ association in Los Angeles, January 2020', 58, 450, SEC, width=RR-L)
    d.line((L, 526, RR, 526), fill=INK, width=4)
    t(L, 618, '1  Why the guide wants to find you, cut out of its first page', 66, 780)
    y = crop('strike.png', L, 658, RR-L)
    t(L, y+72, 'A peremptory strike sends a juror home, normally without any reason given.', 60, 550, SEC, width=RR-L)
    y += 116
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  How it finds you', 66, 780)
    y += 130
    w1 = 1640
    x2 = RR-w1
    t(L, y+50, 'The question on the slide', 50, 600, SEC)
    t(x2, y+50, 'What the guide says it is for', 50, 600, SEC)
    y += 74
    crop('wall_question.png', L, y, w1, h=300)
    y = crop('pro_trump.png', x2, y, w1, pad=30, h=300)
    y += 26
    t(x2, y+52, 'The title of that set', 50, 600, SEC)
    low = crop('slide_title.png', x2, y+76, w1, pad=20)
    rows = (('Bumper stickers', 'Column A, “Proud to be an American”, or column B, “Coexist”?'),
            ('Two waiting rooms', 'CNN or FOX on the TV. “Which waiting room would you prefer?”'),
            ('Trump', '“'+S['Trump']['words']+'”'),
            ('Obama', '“'+S['Obama']['words']+'”'),
            ('Guns', '“'+S['Guns']['words']+'”'),
            ('Immigration', '“'+S['Immigration']['words']+'”'),
            ('Monuments', '“'+S['Monuments']['words']+'”'),
            ('Business', '“'+S['Business']['words']+'”'),
            ('Jury trials', '“'+S['Jury trials']['words']+'”'))
    # the nine questions of the set, left of its title and under it
    t(L, y+52, 'Nine more questions, from a whole set of slides', 50, 600, SEC)
    a, b = y+76, low+14
    for i, (k, s) in enumerate(rows):
        col = i < 6
        x = L if col else x2
        z = a if col else b
        t(x, z+58, k, 56, 800, RUST)
        z = para(x, z+120, s, 56, w1, 480, lh=1.14)-18
        if col:
            a = z-4
        else:
            b = z+10
    y = max(a, b)+14
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '3  This magazine’s guides: only one side', 66, 780)
    t(x2, y+92, '4  The same two authors teach a class today', 66, 780, width=w1)
    y += 120
    for n, s1, s2 in ((len(A), 'articles on juries', 'on the magazine’s website'), (len(right), 'is a guide to finding', 'conservative jurors'), (len(left), 'is a guide to finding', 'liberal jurors')):
        c = RUST if n == 1 else INK
        t(L+190, y+150, str(n), 176, 700, c, 'm', serif=True)
        t(L+400, y+84, s1, 60, 550)
        t(L+400, y+152, s2, 60, 550)
        y += 166
    q = y-3*166
    z = t(x2, q+150, '$100', 176, 700, serif=True)
    t(x2+z+50, q+84, '68 minutes,', 60, 550)
    t(x2+z+50, q+152, 'not sold to the public', 60, 550)
    t(x2, q+262, 'One buyer’s takeaway, in a review', 50, 600, SEC)
    para(x2, q+380, '“Weaponize Trump-y words”', 116, w1, 600, lh=1.1, mark='“Weaponize Trump-y words”')
    y += 26
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Lawyers for the companies that get sued sort jurors by party, too. The slides ask about Obama, too. We don’t say that any of this breaks a law.', SEC),
                   ('A second part was to help lawyers connect with the conservatives who stay. The guide says many judges might not allow most of these questions.', SEC),
                   ('Sources: Advocate, January 2020, with its slides; its list “Juries and Jury Selection”, counted by title on Dec. 30, 2026; Trial Guides. Marks are ours.', MUTE)):
        y += 66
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
