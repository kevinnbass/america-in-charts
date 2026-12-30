"""Draws CARD.png and two previews: the White House's sentence on its target, Facebook's answer, CARE's two rounds of ads, and YouTube's list."""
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

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.24, serif=True, mark=''):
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
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    def crop(name, y):
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (RR-L-46)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+30
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+23, y+15))
        return y+h

    Q = {r['no']: r for r in table('quotations')}
    C = {r['round']: r for r in table('care_ad_rounds')}
    N = table('youtubes_nine_commentators')
    a, b = C['summer round'], C['veterans round']
    n = [len(r['states'].split(', ')) for r in (a, b)]
    need('latino, black and conservative audiences' in Q['1']['exact words'] and 'CARE US for conservative audiences' in Q['3']['exact words'], 'the two passages')
    need(a['free ads from Facebook'] in Q['5']['exact words'] and b['people reached'] in Q['11']['exact words'] and '2M people' in Q['5']['exact words'], 'the numbers')
    need(b["who the ads were for, in CARE's words"] in Q['9']['exact words'] and n == [14, 12] and len(N) == 9, 'the rounds')

    t(L, 200, 'Biden’s White House had a target:', 216, 600, serif=True, width=RR-L)
    t(L, 422, '“conservative audiences”', 216, 600, RUST, serif=True)
    t(L, 534, 'The COVID vaccine, 2021. Three passages cut out of e-mails that the House Judiciary Committee published in 2024.', 58, 450, SEC, width=RR-L)
    d.line((L, 580, RR, 580), fill=INK, width=4)

    def head(y, no, s, who):
        t(L, y+82, f'{no}  {s}', 74, 780, width=RR-L)
        t(L, y+152, who, 50, 500, SEC, width=RR-L)
        return y+180

    y = head(580, 1, 'The White House says who it is trying to target', 'Its digital director to YouTube, February 25, 2021')
    y = crop('target.png', y)
    say = Q['1']['exact words']
    say = say[say.index('the primary'):say.index(', but')].replace("'", '’')
    y = para(L, y+150, '“'+say+'”', 129, RR-L, 600, lh=1.14, mark='conservative audiences”')-60
    d.line((L, y, RR, y), fill=INK, width=4)
    y = head(y, 2, 'Facebook says who is working on them', 'Nick Clegg, its head of global affairs, to the White House, May 28, 2021')
    y = crop('care.png', y)
    y += 16
    z = t(L, y+226, a['free ads from Facebook'], 250, 700, RUST, serif=True)
    t(L+z+60, y+130, 'in free ads is what Facebook gave the charity CARE', 72, 650, width=RR-L-z-60)
    t(L+z+60, y+216, 'for one round, in the summer of 2021', 72, 450, SEC)
    y += 300
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+82, '3  Two rounds of CARE’s ads', 74, 780)
    y += 110
    x2, w1 = 1840, 1660
    low = 0
    for x, r, big, words, mark in ((L, a, 'Summer', '“'+a["who the ads were for, in CARE's words"]+'”', 'conservative adults'), (x2, b, 'September', '“'+b["who the ads were for, in CARE's words"]+'”', 'politically conservative adults')):
        k = t(x, y+70, big, 72, 800, RUST)
        t(x+k+26, y+70, f"{r['people reached']} people reached", 54, 500, SEC)
        v = para(x, y+156, ('Hoped to ' if x == L else 'Ads ')+words, 74, w1, 500, lh=1.2, mark=mark)
        v = para(x, v+4, 'The faces: '+r['faces'], 54, w1, 650, lh=1.25, serif=False)
        s = r['states'].replace('Washington, District of Columbia', 'Washington, D.C.')
        v = para(x, v+4, s, 46, w1, 450, SEC, lh=1.3, serif=False)
        low = max(low, v)
    y = low-6
    d.line((L, y, RR, y), fill=INK, width=4)
    y = head(y, 4, 'For Biden’s relief package, YouTube suggested progressives as the voices', 'YouTube to the White House, January 28, 2021: nine names for interviews')
    y = crop('voices.png', y)+36
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('The White House named Latino and Black audiences first, and the video it wanted was meant for everybody. None of these e-mails has it ordering CARE’s ads.', SEC),
                   ('The summer ads were served by age and state, not by politics. The $382,000 is for that round only. YouTube’s list was about the relief package, not the vaccine.', SEC),
                   ('Sources: House Judiciary Committee, appendix of May 1, 2024, printed pages 718, 422 and 709; CARE’s pages of July 30 and September 8, 2021, and February 11, 2022.', MUTE)):
        y += 66
        t(L, y, s, 48, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
