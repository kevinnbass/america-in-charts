"""Draws CARD.png and three previews: the sentence and the two lists cut out of page 19 of the guide, and how it goes on."""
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


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        long = d.textlength(s, font=font(size, w, serif))
        need((x+long if a == 'l' else x) <= RR+4 and (x if a == 'l' else x-long) >= L, 'over the edge: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return long

    def para(x, y, s, size, width, w=480, c=INK, lh=1.2, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.31), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, width):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-46, round(z.height*(width-46)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+40
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+23, y+20))
        return y+h

    Q = {r['key']: r['exact words'] for r in table('quotations')}
    F, C = table('out_and_in'), {r['what']: r['number'] for r in table('what_was_counted')}

    def words(key, part):
        need(part in Q[key], 'words of the guide: '+key)
        return '“'+part+'”'

    t(L, 206, 'A health charity on winning Republicans:', 200, 600, serif=True, width=RR-L)
    t(L, 424, 'scrap '+words('sentence', 'all language of equality'), 220, 600, RUST, serif=True, width=RR-L)
    t(L, 540, 'From the Robert Wood Johnson Foundation’s guide of 2010 on how to talk about health and poverty', 62, 450, SEC, width=RR-L)
    d.line((L, 588, RR, 588), fill=INK, width=4)
    t(L, 682, '1  The sentence, cut out of page 19', 66, 780)
    cw = 2360
    y2 = crop('sentence.png', L, 722, cw)
    x, w = L+cw+70, RR-L-cw-70
    n = C['Americans asked'].replace('more than ', '')
    t(x, 786, 'For the whole guide they asked more than', 62, 600, SEC, width=w)
    t(x, 990, n+' people', 240, 700, RUST, serif=True, width=w)
    t(x, 1096, 'over four years.', 54, 480, SEC, width=w)
    para(x, 1192, f"The part on equality comes from interviews with {C['Interviews behind the part on equality']} congressional staffers and health experts.", 50, w, 480, SEC, 1.3, False)
    y = max(y2, 1370)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '2  What went out, what came in: the two lists on the same page', 66, 780)
    y += 206
    half = 1670
    for x, name, head, c in ((L, 'out.png', 'Out went', RUST), (RR-half, 'in.png', 'In came', INK)):
        t(x, y, head, 84, 700, c, serif=True)
    need(len([r for r in F if r['list'] == 'out']) == 5 and len(F) == 10, 'the two lists')
    y += 34
    e = crop('out.png', L, y, half)
    t(L, e+90, 'To Republicans that sounded like', 52, 480, SEC, width=half)
    ends = [para(L, e+178, words('taking', 'taking away from the well-off and giving to the poor'), 69, half, 560, lh=1.18),
            crop('in.png', RR-half, y, half)]
    y = max(ends)+40
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+94, '3  How the guide goes about it', 66, 780)
    y += 200
    cols, w = (L, L+1160, L+2320), 1080
    ends = []
    for x, head, key, part, mark, page in zip(cols, ('Whom it has to win', 'What it brings in', 'What it starts with'), ('why', 'receptive', 'later'),
                                              ('more Republicans that needed to be convinced', 'more receptive to the idea that society also has a role to play', 'the later introduction of ideas where there is more disagreement'),
                                              ('needed to be convinced”', 'society also has a role to play”', 'more disagreement”'), (19, 5, 19)):
        t(x, y, head, 72, 800, RUST)
        lead = {'why': 'It found that there were', 'receptive': 'Personal responsibility. That made people', 'later': 'Ideas that both parties share. That helps with'}[key]
        z = para(x, y+78, lead, 52, w, 480, SEC, 1.25, False)
        z = para(x, z+22, words(key, part), 76, w, 560, lh=1.18, mark=mark)
        t(x, z-8, f'page {page}', 44, 500, MUTE)
        ends.append(z-8)
    y = max(ends)+44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in (('The guide is from 2010. It describes how Democrats think, too, and calls all this common ground. The words were to go for everybody, not only for Republicans.', SEC),
                 ('An outside research firm wrote the part on equality. Talk of racial disparities did poorly with every audience except Black respondents.', SEC),
                 ('Source: “A New Way to Talk About the Social Determinants of Health”, copy at the Illinois health department, read on Dec. 30, 2026. The marks are ours.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, c, width=RR-L)
    y = int(y+56)
    need(y <= W*1.2, f'too tall: {y}')
    return im.crop((0, 0, W, y))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
