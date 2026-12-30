"""Draws CARD.png and three previews: Harvard's tip on Trump supporters, its tips for the protests of June 2020, and what its 396 tip sheet titles name."""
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

    A, F = table('all_396_tip_sheets'), table('quotations')
    R = [r['title'] for r in A if r['names Trump, conservatives or the far right'] == 'yes']
    left = [r['title'] for r in A if r['names Democrats, liberals or the left'] == 'yes']
    LEFT = [r['words'] for r in table('words_in_the_titles') if r['side'] == 'left' and r['titles that have them'] == '0']
    need(len(A) == 396 and len(R) == 6 and not left and len(LEFT) == 11, 'the count')
    say = {(r['day'], r['place']): r['exact words'] for r in F}
    def crop(name, x, y, scale, right=RR):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((round(z.width*scale), round(z.height*scale)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, right, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, right-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+23, y+20))
        return y+h

    def width(name):
        with Image.open(ROOT/'build/crops'/name) as z:
            return z.width

    t(L, 200, 'Harvard told reporters to be skeptical', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'of Trump supporters who offer help', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 526, 'The Journalist’s Resource, a Harvard website that teaches reporters how to cover the news. Counted: the titles of all 396 tip sheets on its list.', 58, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)
    z = t(L, 672, '1  On Trump supporters', 84, 780)
    t(L+z+40, 672, 'January 8, 2021, two days after the riot at the Capitol', 56, 500, SEC)
    y = crop('skeptical.png', L, 716, (RR-L-46)/width('skeptical.png'))+26
    y = crop('attention.png', L, y, (RR-L-46)/width('attention.png'))+40
    d.line((L, y, RR, y), fill=INK, width=4)
    z = t(L, y+100, '2  On the protesters of June 2020', 84, 780)
    t(L+z+40, y+100, '10 tips under the headline “America uprising”', 56, 500, SEC)
    y += 144
    y = crop('tip10.png', L, y, (RR-L-46)/width('tip10.png'))+26
    y = crop('tip7.png', L, y, (RR-L-46)/width('tip7.png'))
    t(L, y+84, 'None of the 10 tips tells reporters to be skeptical of the protesters.', 66, 700, RUST, width=RR-L)
    y += 130
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+100, '3  Who is named in the titles of Harvard’s 396 tip sheets', 84, 780, width=RR-L)
    y += 130
    x2 = 2560
    a = t(L, y+190, str(len(R)), 230, 700, RUST, serif=True)
    t(L+a+36, y+110, 'name Trump, conservatives', 60, 700)
    t(L+a+36, y+184, 'or the far right', 60, 700)
    a = t(x2, y+190, str(len(left)), 230, 700, BLUE, serif=True)
    t(x2+a+36, y+110, 'name Democrats, liberals', 60, 700, width=RR-x2-a-36)
    t(x2+a+36, y+184, 'or the left', 60, 700)
    low = y+290
    for s in R:
        s = s.split(' from ')[0]+' …' if 'rallies' in s else s
        low = para(L, low, s, 56, x2-L-100, 480, lh=1.14)+20
        k = low
    yy = y+290
    t(x2, yy, 'Searched, none in a title:', 50, 600, SEC)
    for i, w in enumerate(LEFT):
        t(x2+(i % 2)*440, yy+78+(i//2)*74, w, 56, 480, serif=True, width=580 if i % 2 else 470)
    y = low-20
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The tip came from a scholar, and its heading speaks of far-right extremists. In November 2022 the same website warned reporters:', SEC),
                   ('“Simplistic portrayals of Trump’s supporters deepens their mistrust of the media and its reporting.” One of the 10 tips of 2020 says', SEC),
                   ('that police officers are human beings. Two of the six titles are about Trump’s policy as president. One more title names Obamacare.', SEC),
                   ('Sources: The Journalist’s Resource, Harvard Kennedy School, the pages and the whole list of tip sheets, read on Dec. 30, 2026. Marks and line breaks are ours.', MUTE)):
        y += 74
        t(L, y, s, 55, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
