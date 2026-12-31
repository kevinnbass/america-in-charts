"""Draws CARD.png and three previews: what the charity spent by year, the sentence of the job ad, the donation page on whose gifts are deductible."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, SAND, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#e9b79f', '#ffe27a'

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
        """words in lines no wider than width; the words of mark stand on yellow, ~ keeps two words together"""
        words, f, line, lines = [z.replace('~', ' ') for z in s.split()], font(size, w, serif), [], []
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
        lines, y0 = lines+[line], y
        for line in lines:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y0-size*.82, x2+8, y0+size*.25), fill=MARK)
            y0 += size*lh
        for line in lines:
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    q = {r['key']: r['the words'] for r in table('the_sentences')}
    Y = table('spending_by_year')
    two = [int(r['the two projects']) for r in Y]
    every = [int(r['everything the charity spent']) for r in Y]
    rest = [int(r['everything but the two projects']) for r in Y]
    need(all(a+b == c for a, b, c in zip(two, rest, every)), 'the parts do not add up')
    GREY = '#d6d0c2'

    def said(key, words):
        """words that stand on the card in quotation marks must stand in the table"""
        need(words in q[key].replace('’', "'"), 'not in the table: '+words)
        return words

    t(L, 214, 'A charity pays for the projects. The job:', 214, 600, serif=True, width=RR-L)
    t(L, 440, '“'+said('work', 'undermine support for MAGA')+'”', 240, 600, RUST, serif=True, width=RR-L)
    y = para(L, 566, 'What the charity of Showing Up for Racial Justice, or SURJ, spent by year. One new director is to lead both projects.', 63, RR-L, 520, SEC, 1.26, serif=False)
    d.line((L, y-34, RR, y-34), fill=INK, width=4)

    # 1 the chart: every dollar the charity spent, the two projects at the foot of each bar
    y = int(y)+74
    t(L, y, '1  Its money for the two projects: $1.0 million in 2022, $2.2 million in 2025', 84, 780, width=RR-L)
    top, base = y+190, y+1690
    k = (base-top)/max(every)
    bw, gap = 560, 330
    x0 = L+60
    big = 112
    while max(d.textlength(f'${n:,}', font=font(big, 680, True)) for n in two) > bw-50:
        big -= 1
    d.line((L, base, RR, base), fill=INK, width=4)
    for i, r in enumerate(Y):
        x = x0+i*(bw+gap)
        a, b = base-round(two[i]*k), base-round(every[i]*k)
        d.rectangle((x, b, x+bw, a-8), fill=GREY)
        d.rectangle((x, a, x+bw, base-2), fill=RUST)
        t(x+bw/2, (a+base)/2+34, f'${two[i]:,}', big, 680, PAPER, a='m', serif=True)
        t(x+bw/2, (a+b)/2+20, f'${rest[i]:,}', 62, 560, INK, a='m', width=bw-40)
        t(x+bw/2, b-30, f'${every[i]:,} in all', 56, 640, SEC, a='m', width=bw+120)
        t(x+bw/2, base+88, r['year'], 80, 760, a='m')
    # the key and the sum, in the empty corner above the short bars
    kx, ky = L+60, top+30
    t(kx, ky+60, f'${sum(two):,}', 190, 640, RUST, serif=True)
    t(kx, ky+146, 'for the two projects in four years', 66, 640)
    d.rectangle((kx, ky+206, kx+52, ky+258), fill=RUST)
    t(kx+78, ky+252, 'the two projects', 58, 600)
    d.rectangle((kx+640, ky+206, kx+692, ky+258), fill=GREY)
    t(kx+718, ky+252, 'everything else it spent', 58, 600)

    # 2 the words
    y = base+180
    d.line((L, y, RR, y), fill=INK, width=4)
    X1, X2 = 1690, 1850
    t(L, y+104, '2  The director’s work, in the job ad', 80, 780, width=X1-L)
    t(X2, y+104, 'Whose gifts are deductible, by SURJ’s own page', 80, 780, width=RR-X2)
    with Image.open(ROOT/'build/crops/job_ad_sentence.png') as z:
        c = z.convert('RGB')
        w = X1-L-60
        c = c.resize((w, round(c.height*w/c.width)), Image.Resampling.LANCZOS)
    d.rectangle((L, y+160, X1, y+160+c.height+60), fill='#ffffff', outline=RULE, width=4)
    im.paste(c, (L+30, y+190))
    low = y+160+c.height+60
    t(L, low+70, 'GRO is short for the director. The pay: $100,000 a year.', 56, 540, SEC, width=X1-L)
    z = para(X2, y+232, '“'+said('not_deductible', 'Because SURJ is a 501c4 organization doing political, advocacy and lobbying work, your gifts are not tax deductible')+'.', 78, RR-X2, 540, lh=1.22, mark='not tax deductible.')
    z = para(X2, z+26, said('deductible', 'For a tax deductible donation, you can donate to Showing Up for Racial Justice Education Fund')+', our 501(c)3.”', 78, RR-X2, 540, lh=1.22, mark='tax deductible donation,')
    t(X2, low+70, 'The Education Fund is the charity in the chart.', 56, 540, SEC, width=RR-X2)
    y = low+126
    d.line((L, y, RR, y), fill=INK, width=4)
    y = para(L, y+82, 'SURJ’s staff do the work and the charity pays SURJ back. That is legal, and the charity reports it. It told the IRS that it did no lobbying and took no part in campaigns for or against candidates. The returns run to 2025 and don’t name the job, which was open on Dec. 31, 2026.', 54, RR-L, 540, SEC, 1.26, serif=False)
    y = para(L, y+4, 'Sources: SURJ Education Fund, tax returns for 2022 to 2025 (Form 990); SURJ’s job ad and donation page, Dec. 31, 2026. Color marks: mine.', 48, RR-L, 480, MUTE, 1.24, serif=False)
    return im.crop((0, 0, W, int(y+10)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
