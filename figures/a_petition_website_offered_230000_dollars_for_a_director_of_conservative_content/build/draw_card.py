"""Draws CARD.png and three previews: the first sentence of a job ad of Change.org's, three more jobs, the job in Italy, and the nine ads that were read."""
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
    ads = {r['job']: r for r in table('nine_ads')}
    said = {r['what']: r['exact words'].replace("'", '’') for r in table('quotations')}
    pay = {(r['job'], r['level']): r for r in table('pay_of_the_four')}
    only = [j for j, r in ads.items() if r['written for'] == 'conservatives only']
    rest = [j for j in ads if j not in only]
    need(len(ads) == 9 and len(only) == 4, 'nine ads, four of them for conservatives')

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, c=INK, lh=1.22, serif=True, mark=''):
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
                d.rectangle((x1-8, y-size*.82, x2+8, y+size*.27), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    # title
    t(L, 212, ads[only[0]]['highest pay a year in the ad']+' a year for a', 216, 600, serif=True)
    t(L, 432, '“'+said['title']+'”', 216, 600, RUST, serif=True, width=RR-L)
    t(L, 548, 'The job was at Change.org, the petition website. More than 100 million people use it every year.', 64, 450, SEC, width=RR-L)
    d.line((L, 598, RR, 598), fill=INK, width=4)
    # 1 the ad
    t(L, 702, '1  What the director was there for, cut out of the ad', 84, 780)
    y0, cw = 750, 2350
    with Image.open(ROOT/'build/crops/director.png') as z:
        z = z.convert('RGB')
        z = z.resize((cw-80, round(z.height*(cw-80)/z.width)), Image.Resampling.LANCZOS)
    y1 = y0+z.height+76
    d.rectangle((L, y0, L+cw, y1), fill='#bdb6a6')
    d.rectangle((L+3, y0+3, L+cw-3, y1-3), fill=z.getpixel((2, 2)))
    im.paste(z, (L+40, y0+38))
    x, w2, p = L+cw+80, RR-L-cw-80, pay[only[0], 'the job']
    t(x, y0+200, p['San Francisco and New York'], 240, 640, RUST, serif=True, width=w2)
    t(x, y0+318, 'a year in San Francisco', 64, 550, SEC, width=w2)
    t(x, y0+398, 'and New York', 64, 550, SEC)
    d.line((x, y0+468, RR, y0+468), fill=RULE, width=4)
    for i, (v, s) in enumerate(((p['Austin, Boston, Chicago, Washington, Los Angeles, Seattle'], 'in six other big cities'), (p['elsewhere in the United States'], 'elsewhere in America'))):
        yy = y0+618+i*222
        t(x, yy, v, 110, 600, serif=True)
        t(x, yy+82, s, 54, 500, SEC, width=w2)
    y = y1+44
    d.line((L, y, RR, y), fill=INK, width=4)
    # 2 three more jobs
    t(L, y+104, '2  Three more jobs, only about conservatives', 84, 780, width=RR-L)
    y += 150
    for i, (job, short, level, s, m) in enumerate((
            ('Conservative External Affairs Director', 'External affairs director', '', 'influence', 'conservative influence campaigns”'),
            ('Head of Conservative Media Relations', 'Head of media relations', 'senior director level', 'media', 'conservative media”'),
            ('Conservative Media Relations Strategist', 'Media relations strategist', 'senior level', 'people', 'podcast hosts and influencers”'))):
        need(job in only, job)
        if i:
            d.line((L, y, RR, y), fill=RULE, width=3)
        t(L, y+122, 'up to', 54, 500, SEC)
        t(L+150, y+122, ads[job]['highest pay a year in the ad'], 132, 620, RUST, serif=True)
        t(L+150, y+198, level or 'the job itself', 48, 500, MUTE)
        t(980, y+82, job, 62, 760, width=RR-980)
        end = para(980, y+172, '“'+said[s]+'”', 76, RR-980, mark=m)
        y = max(end-20, y+232)+10
    d.line((L, y, RR, y), fill=INK, width=4)
    # 3 Italy, 4 the nine
    top, x2, w1 = y, 1900, 1660
    t(L, y+104, '3  It isn’t only America', 84, 780)
    italy = ads['Communications Manager, Italy']
    need(italy['state'] == 'open 2026-12-30', 'Italy')
    z = t(L, y+262, italy['highest pay a year in the ad'], 150, 620, RUST, serif=True)
    t(L+z+44, y+194, 'Communications Manager, Italy', 54, 760, width=w1-z-44)
    t(L+z+44, y+262, 'a year, open on December 30, 2026', 54, 500, SEC, width=w1-z-44)
    left = para(L, y+382, '“'+said['Italy']+'”', 76, w1, mark='conservative audience segments')
    d.line((L, left-24, x2-130, left-24), fill=RULE, width=3)
    t(L, left+56, 'Until 2012, The Nation wrote, Change had', 54, 500, SEC, width=w1)
    left = para(L, left+146, '“'+said['2012']+'”', 72, w1)
    d.line((x2-70, y+40, x2-70, y+880), fill=RULE, width=3)
    t(x2, y+104, '4  Nine ads, four only about conservatives', 84, 780, width=RR-x2)
    yy = y+196
    names = {'Marketing & Communications Manager, Head of Change.org, Germany': 'Head of Change.org, Germany', 'Marketing & Communications Manager, UK Market Lead': 'UK Market Lead', 'Sr. Product Manager, Internal Tools & Analysis': 'Senior Product Manager'}
    for j in only+rest:
        on = j in only
        d.rectangle((x2, yy-38, x2+38, yy), fill=RUST if on else '#c9c2b2')
        t(x2+64, yy, names.get(j, j), 54, 680 if on else 480, INK if on else SEC, width=RR-x2-64)
        yy += 72
    t(x2, yy+18, 'Red: only about conservatives. Only about liberals: none.', 54, 600, SEC, width=RR-x2)
    y = max(left, yy+60)+10
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Against a big reading: Change says it is “an open platform designed to serve people across the full range of viewpoints”.', INK),
                   ('We read nine ads and not every ad that Change ever ran: four American ones that are closed, and the five that were open on December 30, 2026.', SEC),
                   ('Three of the four jobs were posted from October to December 2025. The ad for the director has no day. The highest pay is for San Francisco and New York.', SEC),
                   ('Sources: the ads on Escape the City, Built In, Built In Austin and Change’s job board. The marks are ours. Every ad with its address on the page.', MUTE)):
        y += 72
        t(L, y, s, 52, 480, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
