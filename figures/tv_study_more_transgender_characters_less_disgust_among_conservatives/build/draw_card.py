"""Draws CARD.png and three previews: sentences cut out of the study's page, the money for the program, and what went with a friendlier view."""
import csv
import re
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY, MARK = '#faf9f5', '#141413', '#4a4843', '#6d6960', '#d8d2c4', '#b23a14', '#77736a', '#f6df8e'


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
    Q = {r['key']: r['exact words'] for r in table('quotations')}
    N = {r['what']: int(r['number']) for r in table('what_was_counted')}
    G = table('grants')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def said(key, s):
        """every passage of s in double quotation marks must stand in the table"""
        for q in re.findall('“(.+?)”', s):
            need(q.replace('‘', "'").replace('’', "'") in Q[key], 'quotation: '+q)
        return s

    def para(x, y, s, size, width, mark, w=480, lh=1.2):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines, m = s.split(), font(size, w, True), [], [], mark.split()
        hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
        need(len(hits) == 1, 'mark: '+mark)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if hits[0] <= i < hits[0]+len(m)]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, x, y, width):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            z = z.resize((width-60, round(z.height*(width-60)/z.width)), Image.Resampling.LANCZOS)
        h = z.height+50
        d.rectangle((x, y, x+width, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+width-3, y+h-3), fill='#ffffff')
        im.paste(z, (x+30, y+25))
        return y+h

    t(L, 196, 'TV study: more transgender characters,', 206, 600, serif=True, width=RR-L)
    t(L, 404, 'less “disgust” among conservatives', 206, 600, RUST, serif=True, width=RR-L)
    t(L, 514, f"University of Southern California, August 2017. {N['Viewers of the show who were asked']} viewers of the doctor show “Royal Pains” were asked.", 58, 450, SEC, width=RR-L)
    d.line((L, 560, RR, 560), fill=INK, width=4)
    t(L, 650, '1  The researchers’ own words, cut out of the university’s page', 66, 780)
    y = crop('disgust.png', L, 690, RR-L)+34
    w1 = 1900
    low = crop('barriers.png', L, y, w1)
    x = L+w1+80
    total = int(G[-1]['dollars awarded'])
    need(sum(int(g['dollars awarded']) for g in G[:-1]) == total == N['Dollars awarded by the CDC on three grants'], 'the sum')
    t(x, y+50, 'Federal money awarded to the program', 60, 600, SEC, width=RR-x)
    t(x, y+126, 'that helped with the TV storyline', 60, 600, SEC, width=RR-x)
    t(x, y+372, f'${total:,}', 300, 700, RUST, serif=True, width=RR-x)
    t(x, y+466, 'by the Centers for Disease Control and Prevention', 52, 450, SEC, width=RR-x)
    yy = y+498
    for g in G[:-1]:
        d.line((x, yy, RR, yy), fill=RULE, width=3)
        t(x, yy+58, f"{g['from'][:4]} to {g['until'][:4]}", 50, 500, SEC)
        t(RR, yy+58, f"${int(g['dollars awarded']):,}", 52, 700, a='r')
        yy += 78
    y = max(low, yy)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '2  Made-up stories went with a friendlier view. News reports didn’t.', 72, 780, width=RR-L)
    y += 126
    x2, x3 = 1240, 1960
    for what, res, key, q, col in ((f"One episode, {N['Minutes of the storyline']} minutes of story", 'More positive', 'episode', '“more positive attitudes” than those who hadn’t seen it', RUST),
                                   ('More such shows', 'More supportive', 'more', '“The more portrayals viewers saw, the more supportive their attitudes.”', RUST),
                                   ('News on transgender issues', 'No effect', 'news', '“had no effect on attitudes”', GRAY)):
        t(L, y+80, what, 62, 700, width=x2-L-50)
        t(x2, y+82, res, 80, 700, col, serif=True)
        t(x3, y+80, said(key, q), 56, 480, serif=True, width=RR-x3)
        y += 118
        d.line((L, y, RR, y), fill=RULE, width=3)
    t(L, y+92, 'The link between conservative politics and a negative view', 62, 700)
    y += 120
    for what, k, col, lab in (('Without two such storylines', 1, GRAY, 'full strength'), ('With two or more', .5, RUST, said('half', 'cut “in half”'))):
        t(L, y+68, what, 58, 500, SEC)
        d.rectangle((x2, y+10, x2+(RR-x2)*k, y+88), fill=col)
        t(x2+28, y+68, lab, 54, 700, '#ffffff')
        y += 96
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+92, '3  How such a story reaches a viewer who doesn’t look for it', 72, 780, width=RR-L)
    y += 124
    xb, wb = 1840, 1660
    for n, row in enumerate(((('The viewer', 'minor', '“might still encounter such characters in minor storylines in mainstream programs”', 'minor storylines'),
                              ('The show', 'history', '“Royal Pains” had “no real history of addressing LGBTQ issues”', 'no real history')),
                             (('The advisers', 'helped', '“We worked closely with the ‘Royal Pains’ writers”', 'worked closely'),
                              ('Their reach', 'shows', '“hundreds of shows”, “Grey’s Anatomy” among them', '“hundreds of shows”,')))):
        low = y
        for x, (head, key, s, m) in zip((L, xb), row):
            said(key, s.replace('“Royal Pains” had ', ''))
            m = '“no real history' if m == 'no real history' else m
            t(x, y+74, head, 66, 800, RUST)
            low = max(low, para(x, y+156, s, 68, wb, m))
        y = low-20
        if n == 0:
            d.line((L, y, RR, y), fill=RULE, width=3)
            y += 8
    y += 20
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The show’s writers had asked for the help. This was a survey: it can’t prove what changed a mind. Liberal viewers were studied, too.', SEC),
                   ('The federal money was for the program. No document here shows that it paid for this study or this storyline.', SEC),
                   ('Sources: USC Annenberg, Aug. 8 and 10, 2017; USAspending.gov; Hollywood, Health & Society, read on Dec. 30, 2026. The marks are ours.', MUTE)):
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
        print(n, p.size)
